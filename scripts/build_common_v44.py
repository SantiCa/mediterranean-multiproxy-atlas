"""Append published calcite oxygen-isotope measurements from Básura cave."""
import argparse

import build_common_v19 as pipeline
from build_common_v22 import native_bp

ROOT = pipeline.ROOT
BASE = ROOT / 'data/processed/atlas-v43.json'
CONTRACT = ROOT / 'scripts/importers/common_v44_sources.json'
RAW = ROOT / 'data/interim/common_v44'


def build(fetch=False):
    pipeline.curator.FAMILIES['cave_isotope'] = 'Isótopos estables'
    return pipeline.build(fetch, baseline=BASE, contract_path=CONTRACT,
                          raw_dir=RAW, version=44, release_date='2026-12-09',
                          age_rule=native_bp)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    build(parser.parse_args().fetch)
