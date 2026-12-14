import argparse
from collections import Counter, defaultdict
import json
import logging
import math
from pathlib import Path

import geopandas as gpd
import networkx as nx
import osmnx as ox
import pandas as pd

# مسیرها نسبت به ریشهٔ مخزن‌اند.
INPUT_REGIONS = "data/mahale.shp"
OUTPUT_DIR = Path("results")
OUTPUT_NAME = "tehran_15min_justice_scores"
PLACE_NAME = "Tehran, Iran"

FULL_WEIGHT_MINUTES = 5.0
WALK_LIMIT_MINUTES = 15.0
LINEAR_ZERO_MINUTES = 20.0
# سرعت نسخهٔ پایه برای اجرای موقت، تا تعیین سناریوی مشترک مرجع.
DEFAULT_REFERENCE_SPEED_MPS = 80.0 / 60.0

# وزن‌های موقت اجرای پایه تا زمان استخراج وزن‌ها از پرسشنامه.
# مجموع این وزن‌ها باید ۱.۰ باشد.
global_weights = {
    "q1_doctor": 0.04, "q2_pharmacy": 0.04, "q3_clinic": 0.04, "q4_hospital": 0.05,
    "q5_kindergarten": 0.03, "q6_school_edu": 0.05, "q8_university": 0.02,
    "q9_local_grocer": 0.05, "q10_supermarket": 0.05, "q11_appliance": 0.03,
    "q12_local_market": 0.04, "q13_mall": 0.03, "q14_park": 0.06, "q15_sports": 0.04,
    "q16_culture": 0.03, "q17_public_space": 0.04, "q18_bus_stop": 0.05,
    "q19_taxi": 0.03, "q20_subway": 0.06, "q21_terminal": 0.02, "q22_main_street": 0.04,
    "q23_post_office": 0.02, "q24_police_fire": 0.04, "q25_worship": 0.03,
    "q26_local_gov": 0.02, "q27_workplace": 0.05
    # (توجه: سوالات 6 و 7 مقاطع تحصیلی در OSM معمولاً با یک تگ school شناخته می‌شوند، لذا در q6_school_edu ادغام شدند)
}

# برچسب فارسی هر دسته برای دیکشنری فیلدهای خروجی
category_labels = {
    "q1_doctor": "پزشک عمومی", "q2_pharmacy": "داروخانه", "q3_clinic": "کلینیک",
    "q4_hospital": "بیمارستان", "q5_kindergarten": "مهدکودک", "q6_school_edu": "مدرسه",
    "q8_university": "دانشگاه", "q9_local_grocer": "نانوایی و میوه‌فروشی",
    "q10_supermarket": "سوپرمارکت", "q11_appliance": "پوشاک و لوازم",
    "q12_local_market": "بازارچه محلی", "q13_mall": "مرکز خرید", "q14_park": "پارک",
    "q15_sports": "فضای ورزشی", "q16_culture": "فرهنگی", "q17_public_space": "فضای عمومی",
    "q18_bus_stop": "ایستگاه اتوبوس", "q19_taxi": "تاکسی", "q20_subway": "مترو",
    "q21_terminal": "پایانه", "q22_main_street": "خیابان اصلی", "q23_post_office": "پست و شهرداری",
    "q24_police_fire": "پلیس و آتش‌نشانی", "q25_worship": "مذهبی",
    "q26_local_gov": "ادارات دولتی", "q27_workplace": "محل کار"
}

# نام فیلدهای شاخص در GeoPackage و Shapefile.
INDEX_COL, INDEX_COL_SHORT = "Index_15Min", "IDX15"


def score_col(cat):
    return f"score_{cat}"


def short_score_col(cat):
    return f"s_{cat.split('_')[0]}"


def raw_col(cat):
    return f"raw_{cat}"


def short_raw_col(cat):
    return f"r_{cat.split('_')[0]}"


def get_category_from_tags(row):
    """نگاشت تگ‌های OpenStreetMap به ۲۷ متغیر پرسشنامه"""
    amenity = row.get('amenity', '')
    shop = row.get('shop', '')
    leisure = row.get('leisure', '')
    highway = row.get('highway', '')
    station = row.get('station', '')
    office = row.get('office', '')

    # 1-4. Healthcare
    if amenity in ['doctors']: return "q1_doctor"
    if amenity == 'pharmacy': return "q2_pharmacy"
    if amenity == 'clinic' or row.get('healthcare') == 'clinic': return "q3_clinic"
    if amenity == 'hospital' or row.get('healthcare') == 'hospital': return "q4_hospital"

    # 5-8. Education
    if amenity == 'kindergarten': return "q5_kindergarten"
    if amenity == 'school': return "q6_school_edu"
    if amenity in ['university', 'college']: return "q8_university"

    # 9-13. Commercial
    if shop in ['bakery', 'greengrocer']: return "q9_local_grocer"
    if shop in ['supermarket', 'convenience']: return "q10_supermarket"
    if shop in ['clothes', 'appliance']: return "q11_appliance"
    if amenity == 'marketplace' or shop == 'department_store': return "q12_local_market"
    if shop == 'mall': return "q13_mall"

    # 14-17. Leisure & Public
    if leisure == 'park': return "q14_park"
    if leisure in ['sports_centre', 'pitch']: return "q15_sports"
    if amenity in ['library', 'cinema', 'arts_centre', 'theatre']: return "q16_culture"
    if amenity == 'cafe' or highway == 'pedestrian': return "q17_public_space"

    # 18-22. Transit
    if highway == 'bus_stop': return "q18_bus_stop"
    if amenity == 'taxi': return "q19_taxi"
    is_station = row.get('railway') == 'station' or row.get('public_transport') == 'station'
    if is_station and (station == 'subway' or row.get('subway') == 'yes'):
        return "q20_subway"
    if amenity == 'bus_station' or row.get('aeroway') == 'terminal': return "q21_terminal"
    if highway in ['primary', 'secondary']: return "q22_main_street"

    # 23-27. Civic & Work
    if amenity in ['post_office', 'townhall']: return "q23_post_office"
    if amenity in ['police', 'fire_station']: return "q24_police_fire"
    if amenity == 'place_of_worship': return "q25_worship"
    if office == 'government': return "q26_local_gov"
    if office == 'company' or row.get('landuse') == 'commercial': return "q27_workplace"

    return None


def walking_weight(minutes):
    """وزن فرصت بر اساس زمان شبکه‌ای، شامل خود دقیقهٔ ۱۵."""
    if minutes > WALK_LIMIT_MINUTES:
        return 0.0
    if minutes <= FULL_WEIGHT_MINUTES:
        return 1.0
    return (LINEAR_ZERO_MINUTES - minutes) / (LINEAR_ZERO_MINUTES - FULL_WEIGHT_MINUTES)


def walking_opportunities(graph, origin, opportunities_by_node, speed_mps, reference_speed_mps):
    """جمع فرصت‌های تنزل‌دار هر دسته در سناریوی اجرا و مرجع."""
    scenario_limit = speed_mps * 60 * WALK_LIMIT_MINUTES
    reference_limit = reference_speed_mps * 60 * WALK_LIMIT_MINUTES
    distances = nx.single_source_dijkstra_path_length(
        graph, origin, cutoff=max(scenario_limit, reference_limit), weight="length"
    )
    raw = dict.fromkeys(category_labels, 0.0)
    reference_raw = dict.fromkeys(category_labels, 0.0)
    for node, distance in distances.items():
        categories = opportunities_by_node.get(node)
        if not categories:
            continue
        # نسبت به حد مسافت، فاصلهٔ دقیق روی مرز را به خود دقیقهٔ ۱۵ نگاشت می‌کند.
        score = walking_weight(distance / scenario_limit * WALK_LIMIT_MINUTES)
        reference_score = walking_weight(distance / reference_limit * WALK_LIMIT_MINUTES)
        for category, count in categories.items():
            raw[category] += count * score
            reference_raw[category] += count * reference_score
    return raw, reference_raw


def normalize_opportunities(raw, reference):
    """مرجع صفر با هشدار در گزارش مرجع مشخص می‌شود و سهم دسته صفر است."""
    return min(raw / reference, 1.0) if reference > 0 else 0.0


def load_weights(path):
    if path is None:
        weights = global_weights
    else:
        with path.open(encoding="utf-8-sig") as file:
            weights = json.load(file)

    if not isinstance(weights, dict) or set(weights) != set(category_labels):
        raise ValueError("فایل وزن‌ها باید یک شیء JSON با دقیقاً ۲۶ کلید دستهٔ خدمت باشد.")
    if any(isinstance(w, bool) or not isinstance(w, (int, float))
           or not math.isfinite(w) or w < 0 for w in weights.values()):
        raise ValueError("وزن‌ها باید عددی، متناهی و نامنفی باشند.")
    if not math.isclose(sum(weights.values()), 1.0, rel_tol=0, abs_tol=1e-6):
        raise ValueError("مجموع وزن‌ها باید یک باشد.")
    return weights


def walking_speed(value):
    speed = float(value)
    if speed <= 0 or not math.isfinite(speed * 60 * WALK_LIMIT_MINUTES):
        raise argparse.ArgumentTypeError("سرعت باید بر حسب متر بر ثانیه، مثبت و متناهی باشد.")
    return speed


def network_centroids(features, graph):
    """محاسبهٔ مرکز هندسی در CRS متریک و بازگرداندن آن به CRS گراف."""
    centroids = features.to_crs(features.estimate_utm_crs()).geometry.centroid
    return centroids.to_crs(graph.graph["crs"])


def main(argv=None):
    parser = argparse.ArgumentParser(description="محاسبهٔ دسترسی ۱۵ دقیقه‌ای محلات تهران")
    parser.add_argument("--reference-speed-mps", type=walking_speed, default=DEFAULT_REFERENCE_SPEED_MPS)
    parser.add_argument("--speed-mps", type=walking_speed, help="سرعت سناریو بر حسب متر بر ثانیه")
    parser.add_argument("--weights-json", type=Path, help="فایل JSON شامل وزن ۲۶ دستهٔ خدمت")
    parser.add_argument("--output-dir", type=Path, default=OUTPUT_DIR)
    args = parser.parse_args(argv)
    try:
        weights = load_weights(args.weights_json)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    speed_mps = args.reference_speed_mps if args.speed_mps is None else args.speed_mps

    args.output_dir.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=args.output_dir / "15min_city_tehran.log",
        filemode="w",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )
    logging.info("سرعت سناریو: %.6f و سرعت مرجع: %.6f متر بر ثانیه", speed_mps, args.reference_speed_mps)
    if args.weights_json is None:
        logging.warning("وزن‌های موقت نسخهٔ پایه استفاده می‌شوند.")
    if args.reference_speed_mps == DEFAULT_REFERENCE_SPEED_MPS:
        logging.info("سرعت مرجع برابر مقدار موقت نسخهٔ پایه است.")

    regions = gpd.read_file(INPUT_REGIONS)
    if regions.empty:
        raise ValueError("لایهٔ محلات خالی است.")

    logging.info("دریافت شبکهٔ پیاده و خدمات تهران")
    graph = ox.graph_from_place(PLACE_NAME, network_type="walk")
    osm_tags = {
        "amenity": ["doctors", "clinic", "pharmacy", "hospital", "kindergarten", "school", "university", "college", "marketplace", "library", "cinema", "arts_centre", "theatre", "cafe", "taxi", "bus_station", "post_office", "townhall", "police", "fire_station", "place_of_worship"],
        "healthcare": ["clinic", "hospital"],
        "shop": ["bakery", "greengrocer", "supermarket", "convenience", "clothes", "appliance", "mall", "department_store"],
        "leisure": ["park", "sports_centre", "pitch"],
        "highway": ["bus_stop", "pedestrian", "primary", "secondary"],
        "station": ["subway"],
        "subway": ["yes"],
        "office": ["government", "company"],
        "landuse": ["commercial"]
    }
    data = ox.features_from_place(PLACE_NAME, osm_tags)
    data = data.loc[data.geometry.notna() & ~data.geometry.is_empty].copy()
    if not data.empty:
        data["category"] = data.apply(get_category_from_tags, axis=1)
        data = data.loc[data["category"].notna()]
    opportunities_by_node = defaultdict(Counter)
    if not data.empty:
        poi_points = network_centroids(data, graph)
        poi_nodes = ox.distance.nearest_nodes(graph, X=poi_points.x.to_numpy(), Y=poi_points.y.to_numpy())
        for node, category in zip(poi_nodes, data["category"]):
            opportunities_by_node[node][category] += 1

    logging.info("مسیریابی محلات و محاسبهٔ فرصت‌های تنزل‌دار")
    origin_points = network_centroids(regions, graph)
    origins = ox.distance.nearest_nodes(graph, X=origin_points.x.to_numpy(), Y=origin_points.y.to_numpy())
    rows, reference_rows = zip(*(
        walking_opportunities(graph, origin, opportunities_by_node, speed_mps, args.reference_speed_mps)
        for origin in origins
    ))
    raw = pd.DataFrame(rows, index=regions.index)
    reference_raw = pd.DataFrame(reference_rows, index=regions.index)
    maxima = reference_raw.max()

    fields = []
    reference_report = []
    index_scores = pd.Series(0.0, index=regions.index)
    for category, label in category_labels.items():
        maximum = maxima[category]
        if maximum == 0:
            logging.warning("مرجع مثبت برای دستهٔ %s وجود ندارد؛ امتیاز نرمال‌شده صفر ثبت شد.", category)
        reference_codes = ""
        if maximum > 0:
            winners = reference_raw[category].eq(maximum)
            reference_codes = "|".join(regions.loc[winners, "CODE"].astype(str))
        reference_report.append({
            "category": category,
            "reference_max": maximum,
            "reference_available": maximum > 0,
            "reference_neighborhood_codes": reference_codes,
            "reference_speed_mps": args.reference_speed_mps,
            "scenario_speed_mps": speed_mps,
            "importance_weight": weights[category],
        })

        scores = raw[category].map(lambda value, maximum=maximum: normalize_opportunities(value, maximum))
        regions[raw_col(category)] = raw[category]
        regions[score_col(category)] = (scores * 100).round(2)
        index_scores += weights[category] * scores
        fields.extend([
            {"short_name": short_raw_col(category), "full_name": raw_col(category),
             "description": f"جمع خام فرصت‌های تنزل‌دار: {label}"},
            {"short_name": short_score_col(category), "full_name": score_col(category),
             "description": f"امتیاز دسترسی ۰ تا ۱۰۰ نسبت به بیشینهٔ تهران: {label}"},
        ])

    regions[INDEX_COL] = (index_scores * 100).round(2)
    category_scores = regions[[score_col(cat) for cat in category_labels]]
    assert category_scores.ge(0).all().all() and category_scores.le(100).all().all()
    assert regions[INDEX_COL].between(0, 100).all()
    fields.append({"short_name": INDEX_COL_SHORT, "full_name": INDEX_COL,
                   "description": "شاخص وزن‌دار شهر ۱۵ دقیقه‌ای (۰ تا ۱۰۰)"})
    rename_map = {field["full_name"]: field["short_name"] for field in fields}

    logging.info("ذخیرهٔ خروجی‌های محلات و گزارش مرجع")
    regions.to_file(args.output_dir / f"{OUTPUT_NAME}.gpkg", driver="GPKG", encoding="utf-8", index=False)
    regions.rename(columns=rename_map).to_file(
        args.output_dir / f"{OUTPUT_NAME}.shp", driver="ESRI Shapefile", encoding="utf-8", index=False
    )
    pd.DataFrame(fields).to_csv(args.output_dir / "field_dictionary.csv", index=False, encoding="utf-8-sig")
    pd.DataFrame(reference_report).to_csv(
        args.output_dir / "category_reference.csv", index=False, encoding="utf-8-sig"
    )


if __name__ == "__main__":
    main()
