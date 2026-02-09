from abstract_parser import AbstractParser
import yaml


class ConfigParser(AbstractParser):
    def __init__(self, path):
        super()

        with open(path) as f:
            self.raw_data = yaml.safe_load(f)
    
        self.config = self._parse_all()

    def _parse_all(self):
        config = {}

        for key in self.raw_data:
            config[key] = self.raw_data[key]
        
        return config

    def get_section(self, section_name: str):
        return self.config.get(section_name)


if __name__ == "__main__":
    parser = ConfigParser("D:/Programming/ml/learning/project/configs/generator.yaml")
    print(parser.get_section('generator'))