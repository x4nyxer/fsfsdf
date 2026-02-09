import yaml


if __name__ == "__main__":
    cfg_path = "./configs/generator.yaml"

    with open(cfg_path, 'r', encoding='utf-8') as file:
        cfg = yaml.safe_load(file)

    print(cfg['generator']['params'])