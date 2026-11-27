"""Append published dinoflagellate counts from core DP30PC."""
import argparse

import build_common_v19 as pipeline

ROOT = pipeline.ROOT
BASE = ROOT / 'data/processed/atlas-v42.json'
CONTRACT = ROOT / 'scripts/importers/common_v43_sources.json'
RAW = ROOT / 'data/interim/common_v43'


def build(fetch=False):
    pipeline.curator.FAMILIES['aquatic_palynomorphs'] = 'Micropaleontología'
    return pipeline.build(fetch, baseline=BASE, contract_path=CONTRACT,
                          raw_dir=RAW, version=43, release_date='2026-11-27')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch', action='store_true')
    build(parser.parse_args().fetch)
