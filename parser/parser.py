import sys
from .DataClass import ZoneType, Hub, Connection, Config
from pydantic import BaseModel, Field, ValidationError, model_validator

class Parser:
    #　データを保存するのに必要なもの　

    # クラスに登録する　　metadataを分解する。→　クラスに値を入れる。
    def init_hub(self, line: str) -> Hub:
        data = line.split()
        meta = {}
        try:
            metadata = data[3].split("[]")
            for attr in metadata:
                option, value = attr.split("=")
                if option == "zone":
                    meta["zone"] = ZoneType(value)
                if option == "color":
                    meta["color"] = value
                if option == "max_drones":
                    meta["max_drones"] = value
            return Hub(name=data[0], x=data[1], y=data[2], **meta)
        except IndexError:
            raise IndexError("IndexError: [hub_type]: <name> <x> <y> [metadata]")


    # クラスに登録
    def init_connection(self, line: str) -> Connection:
        data = line.split()
        try:
            for c in data:
                if c in "-"
            name1, name2 = data[0].split("-")
            metadata = data[1].split("[]")
            option, value = metadata.split("=")
            return Connection(name1=name1, name2=name2, max_link_capacity=value)
        except ValidationError as e:
            for err in e.errors():
                print(f"{line}行目でエラー: {err["msg"]}")




    #　ファイルを読む（上にひつような関数を作成する）コメント行は飛ばす、でーたクラスの作成
    def read_config(self):
        hub = []
        connection = []
        if len(sys.argv) < 2:
            raise IndexError("IndexError: No input file specified.")
        file_name = sys.argv[1]
        with open(file_name, 'r') as f:
            for line in f:
                if line.startswith("#") or not line.strip():
                    continue
                elif not ":" in line:
                    raise ValueError (
                        f"ValueError: Invalid configuration file format (Line {line_num-comment_line}).",
                        "usage: ", #⭐書き方には2つのタイプがあることを説明する文を追加
                        "[hub_type]: <name> <x> <y> [metadata]",
                        "connection; <name1>-<name2> [metadata]",
                        sep="\n"
                    )
                name, data = line.split(":", 1)
                name = name.strip()
                try:
                    if name == "nb_drones":
                        # if (line_num - comment_line) != 1:
                        #     raise ValueError("ConfigError: The first line must define the nb_drones")
                        nb_drones = int(data.strip())
                    elif name == "start_hub":
                        start_hub = self.init_hub(data.strip())
                        start_hub.max_drones = nb_drones
                    elif name == "end_hub":
                        end_hub = self.init_hub(data.strip())
                        end_hub.max_drones = nb_drones
                    elif name == "hub":
                        hub.append(self.init_hub(data.strip()))
                    elif name == "connection":
                        connection.append(self.init_connection(data.strip()))
                except ValidationError as e:
                    print(e)
            return Config(nb_drones=nb_drones, start=start_hub, end=end_hub, hub=hub, connection=connection)


def init_data() -> Config:
    init = Parser()
    data = init.read_config()
    return data

data = init_data()
print(data)
