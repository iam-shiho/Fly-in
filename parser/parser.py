from enum import Enum
from pydantic import BaseModel, Field, ValidationError, model_validator

class Parser:
    #　データを保存するのに必要なもの　
    def __init__(self):
        pass


    # クラスに登録する　　metadataを分解する。→　クラスに値を入れる。
    def init_hub(self, line: str) -> Hub:
        data = line.sprit()
        try:
            metadata = data[3].sprit().split("[]")
            for attr in metadata:
                option, value = attr.sprit("=")
                if option == "zone":
                    zone = value
                if option == "color":
                    color = value
                if option == "max_drones"
                    max_drones = value
            return Hub(data[0], data[1], data[2], ZoneType(zone), color, max_drones)
        except IndexError:
            raise IndexError("IndexError: [hub_type]: <name> <x> <y> [metadata]")


    # クラスに登録
    def init_connection(self, line: str) -> Connection:
        data = line.sprit()
        try:
            name1, name2 = data[0].sprit("-")
            metadata = data[1].sprit().split("[]")
            option, value = metadata.sprit("=")
            return Connection(name1, name2, value)


    #　ファイルを読む（上にひつような関数を作成する）コメント行は飛ばす、でーたクラスの作成
    def read_config(self):
        comment_line = 0
        hub = []
        connection = []
        if len(sys.argv) < 2:
            raise IndexError("IndexError: No input file specified.")
        file_name = sys.argv[1]
        with open(file_name, 'r') as f:
            for line_num, line in enumerate(f, start=1):
                if line.startswith("#"):
                    comment_line += 1
                    continue
                elif not ":" in line:
                    raise ValueError (
                        f"ValueError: Invalid configuration file format (Line {line_num-comment_line}).",
                        "usage: ", ⭐書き方には2つのタイプがあることを説明する文を追加
                        "[hub_type]: <name> <x> <y> [metadata]",
                        "connection; <name1>-<name2> [metadata]"
                        sep="\n"
                    )
                name, data = line.split(":", 1)
                name = name.strip()
                if name == "nb_drones":
                    if (line_num - comment_line) != 1:
                        raise ValueError("ConfigError: The first line must define the nb_drones")
                    nb_drones = data
                elif name == "start_hub":
                    start_hub = init_hub(data.strip())
                elif name == "end_hub":
                    end_hub = init_hub(data.strip())
                elif name == "hub":
                    hub.append(init_hub(data.strip()))
                elif name == "connection":
                    connection.append(init_connection(data.strip()))
                return Config(nb_drones, start_hub, end_hub, hub, connection)
            except ValidationError as e:
                for err in e.errors():
                    print(f"{line}行目でエラー: {err["msg"]}")


    # def init_data(self) -> Config:
    #     if len(sys.argv) < 2:
    #         raise IndexError("IndexError: No input file specified.")
    #     file_name = sys.argv[1]
    #     read_config
    #     return Config()
