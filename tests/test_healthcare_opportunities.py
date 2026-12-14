from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
from xml.etree import ElementTree

import geopandas as gpd
import networkx as nx
import osmnx as ox

from src import main as model


class HealthcareOpportunitiesTest(TestCase):
    def test_each_osm_element_counts_once_with_one_or_both_tags(self):
        tag_options = (("amenity",), ("healthcare",), ("amenity", "healthcare"))
        longitudes = (51.30, 51.35, 51.40)
        latitude = 35.70
        sample = ElementTree.Element("osm", version="0.6")
        for code, (longitude, tag_keys) in enumerate(zip(longitudes, tag_options), start=1):
            for offset, service in enumerate(("clinic", "hospital")):
                feature = ElementTree.SubElement(
                    sample, "node", id=str(2 * code + offset), lat=str(latitude), lon=str(longitude)
                )
                for key in tag_keys:
                    ElementTree.SubElement(feature, "tag", k=key, v=service)

        locations = gpd.points_from_xy(longitudes, [latitude] * len(longitudes), crs="EPSG:4326")
        regions = gpd.GeoDataFrame({"CODE": range(1, len(longitudes) + 1)}, geometry=locations)
        graph = nx.MultiDiGraph(crs="EPSG:32639")
        for code, point in zip(regions["CODE"], locations.to_crs(graph.graph["crs"])):
            graph.add_node(code, x=point.x, y=point.y)

        with TemporaryDirectory() as directory:
            fixture = Path(directory) / "healthcare.osm"
            ElementTree.ElementTree(sample).write(fixture, encoding="utf-8", xml_declaration=True)
            origin_file = Path(directory) / "origins.gpkg"
            regions.to_file(origin_file, driver="GPKG", index=False)
            output_dir = Path(directory) / "results"

            def read_fixture(place, tags):
                # همان قواعد فیلتر OSMnx روی نمونهٔ محلی اجرا می‌شوند.
                return ox.features.features_from_xml(fixture, tags=tags)

            with (
                patch.object(model, "INPUT_REGIONS", origin_file),
                patch.object(ox, "graph_from_place", return_value=graph),
                patch.object(ox, "features_from_place", side_effect=read_fixture),
                self.assertLogs(level="WARNING"),
            ):
                model.main(["--output-dir", str(output_dir)])

            scores = gpd.read_file(output_dir / f"{model.OUTPUT_NAME}.gpkg").set_index("CODE")
            for code, tag_keys in enumerate(tag_options, start=1):
                for category in ("q3_clinic", "q4_hospital"):
                    with self.subTest(tags=tag_keys, category=category):
                        self.assertEqual(scores.at[code, model.raw_col(category)], 1.0)
