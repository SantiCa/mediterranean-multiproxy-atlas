"""Append six published pollen-based seasonal climate sequences."""
import argparse

import build_common_v19 as pipeline
from build_common_v36 import calendar_bp

ROOT = pipeline.ROOT
BASE = ROOT / 'data/processed/atlas-v38.json'
CONTRACT = ROOT / 'scripts/importers/common_v39_sources.json'
RAW = ROOT / 'data/interim/common_v39'


def build(fetch=False):
    pipeline.curator.FAMILIES['pollen_climate'] = 'Polen'
    return pipeline.build(fetch, baseline=BASE, contract_path=CONTRACT,
                          raw_dir=RAW, version=39, release_date='2026-11-27',
                          age_rule=calendar_bp)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    build(parser.parse_args().fetch)
