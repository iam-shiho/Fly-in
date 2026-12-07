from enum import Enum

class ZoneType(Enum):
    NORMAL = "normal"
    BLOCKED = "blocked"
    RESTRICTED = "Restricted"
    PRIORITY = "priotity"

class Parse:
    #データを保存するのに必要なもの　
    def __init__(self):
        pass

    # 3つの文章ごとにプロセッサーを分ける？？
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
                    line = line.strip()

            except: エラー
