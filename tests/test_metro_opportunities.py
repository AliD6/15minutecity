from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
from xml.etree import ElementTree

import geopandas as gpd
import networkx as nx
import osmnx as ox

from src import main as model


class MetroOpportunitiesTest(TestCase):
    def test_only_stations_with_explicit_metro_service_contribute(self):
        cases = {
            "station_subway": ({"railway": "station", "station": "subway"}, 1),
            "railway_station_subway_yes": ({"railway": "station", "subway": "yes"}, 1),
            "public_transport_station": ({"public_transport": "station", "subway": "yes"}, 1),
            "both_metro_tags": ({"railway": "station", "station": "subway", "subway": "yes"}, 1),
            "non_metro_railway_station": ({"railway": "station", "landuse": "commercial"}, 0),
            "train_stop": (
                {"railway": "stop", "public_transport": "stop_position", "station": "subway", "subway": "yes"},
                0,
            ),
            "metro_entrance": ({"railway": "subway_entrance", "subway": "yes"}, 0),
            "metro_platform": ({"public_transport": "platform", "subway": "yes"}, 0),
        }
        longitudes = [51.30 + index * 0.03 for index in range(len(cases))]
        latitude = 35.70
        sample = ElementTree.Element("osm", version="0.6")
        for feature_id, (longitude, (tags, _)) in enumerate(zip(longitudes, cases.values()), start=1):
            feature = ElementTree.SubElement(
                sample, "node", id=str(feature_id), lat=str(latitude), lon=str(longitude)
            )
            for key, value in tags.items():
                ElementTree.SubElement(feature, "tag", k=key, v=value)

        locations = gpd.points_from_xy(longitudes, [latitude] * len(cases), crs="EPSG:4326")
        regions = gpd.GeoDataFrame({"CODE": list(cases)}, geometry=locations)
        graph = nx.MultiDiGraph(crs="EPSG:32639")
        for code, point in zip(cases, locations.to_crs(graph.graph["crs"])):
            graph.add_node(code, x=point.x, y=point.y)

        with TemporaryDirectory() as directory:
            fixture = Path(directory) / "metro.osm"
            ElementTree.ElementTree(sample).write(fixture, encoding="utf-8", xml_declaration=True)
            origins = Path(directory) / "origins.gpkg"
            regions.to_file(origins, driver="GPKG", index=False)
            output = Path(directory) / "results"

            def read_fixture(place, tags):
                return ox.features.features_from_xml(fixture, tags=tags)

            with (
                patch.object(model, "INPUT_REGIONS", origins),
                patch.object(ox, "graph_from_place", return_value=graph),
                patch.object(ox, "features_from_place", side_effect=read_fixture),
                self.assertLogs(level="WARNING"),
            ):
                model.main(["--output-dir", str(output)])

            scores = gpd.read_file(output / f"{model.OUTPUT_NAME}.gpkg").set_index("CODE")
            for code, (_, expected) in cases.items():
                with self.subTest(case=code):
                    self.assertEqual(scores.at[code, model.raw_col("q20_subway")], expected)
