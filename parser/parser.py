from enum import Enum
from pydantic import BaseModel, Field, ValidationError, model_validator

class Parser:
    #　データを保存するのに必要なもの　
    def __init__(self):
        pass


    # クラスに登録する
    def init_hub(self, line: str) -> Hub:
        


    # クラスに登録
    def init_connection(self, line: str) -> Connection:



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
                elif ":" in line:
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
                    try:
                        nb_drones = int(data)
                    except ValueError:
                        raise ValueError("ValueError: nb_drones is positive integer")
                elif name == "start_hub":
                    start_hub = init_hub(data.strip())
                elif name == "end_hub":
                    end_hub = init_hub(data.strip())
                elif name == "hub":
                    hub.append(init_hub(data.strip()))
                elif name == "connection":
                    connection.append(init_connection(data.strip()))
            except ValidationError as e:
                for err in e.errors():
                    print(f"{line}行目でエラー: {err["msg"]}")


    # def init_data(self) -> Config:
    #     if len(sys.argv) < 2:
    #         raise IndexError("IndexError: No input file specified.")
    #     file_name = sys.argv[1]
    #     read_config
    #     return Config()
