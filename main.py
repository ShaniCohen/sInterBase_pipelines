from typing import Dict
import pandas as pd
import numpy as np
from os.path import join, split, dirname, basename, abspath
import json
import sys
import os
import logging
logging.basicConfig(level=logging.DEBUG, stream=sys.stdout, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


ROOT_PATH = os.path.realpath(os.path.dirname(__file__))
if ROOT_PATH not in sys.path:
    sys.path.append(ROOT_PATH)
print(f"\nROOT_PATH: {ROOT_PATH}")


class PipelinesRunner:
    def __init__(self, version: str, config_path: str):
        self.logger = logger
        self.logger.info(f"initializing PipelinesRunner, version = {version}")
        self.version = version

        # load & update configurations on-the-fly
        with open(config_path, 'r', encoding='utf-8') as f:
            configs = json.load(f)
        # runner
        configs['runner']['input_data_path'] = configs['runner']['remote_data_path'] if 'shanisa' in ROOT_PATH else configs['runner']['local_data_path']
        configs['runner']['output_data_path'] = join(configs['runner']['input_data_path'], 'outputs')
        # data loader
        # for _dir in ['interactions_dir', 'rna_dir', 'proteins_dir', 'go_annotations_dir', 'clustering_dir']:
        #     configs['data_loader'][_dir] = join(configs['runner']['input_data_path'], configs['data_loader'][_dir])

    def run(self):
        self.logger.info(f"--------------   run starts   --------------")

        data_loader = DataLoader(self.configs['data_loader'], self.logger)
        data_loader.load_and_process_data()

        # TODO: add more pipeline steps here
        
        self.logger.info(f"--------------   run completed   --------------")


if __name__ == "__main__":
    config_path = os.path.join(ROOT_PATH, 'configurations', 'config.json')
    pipelines_runner = PipelinesRunner(version='0.0.1', config_path=config_path)
    pipelines_runner.run()
