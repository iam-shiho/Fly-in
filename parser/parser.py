from enum import Enum
from pydantic import BaseModel, Field, ValidationError, model_validator

class Parser:
    #データを保存するのに必要なもの　
    def __init__(self):
        pass

    # 有効な名前と
    def

    #ファイルを読む（上にひつような関数を作成する）コメント行は飛ばす
    def read_config(self):
        comment_line = 0
        if len(sys.argv) < 2:
            raise IndexError("IndexError: No input file specified.")
        file_name = sys.argv[1]
        with open(file_name, 'r') as f:
            try:
                for line_num, line in enumerate(f, start=1):
                    if line.startswith("#"):
                        comment_line += 1
                        continue
                    if 
                    name, data = line.split(":", 1)
                    name = name.strip()

                    if name == "start_hub"
                    elif name == "end_hub"
                    elif name == "hub"
                    elif name == "connection"

            except ValidationError as e:
                    for err in e.errors():
                        print(f"{line}行目でエラー: {err["msg"]}")
