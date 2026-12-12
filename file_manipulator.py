import sys


if (sys.argv[1] == "reverse"):
    try:
        with open(sys.argv[2], "r", encoding="utf-8") as f:
            content = f.read()
            rev = content[::-1]
        with open(sys.argv[3], "w", encoding="utf-8") as f:
            f.write(rev)
    except FileNotFoundError:
        print("ファイルが見つかりませんでした")
    except Exception as e:
        print(f"予期しないエラーが発生しました: {e}")

if(sys.argv[1] == "copy"):
    try:
        with open(sys.argv[2], "r", encoding="utf-8") as f:
            content = f.read()
            cp = content
        with open(sys.argv[3], "w", encoding="utf-8") as f:
            f.write(cp)
    except FileNotFoundError:
        print("ファイルが見つかりませんでした")
    except Exception as e:
        print(f"予期しないエラーが発生しました : {e}")

if(sys.argv[1] == "duplicate-contents"):
    try:
        with open(sys.argv[2], "r", encoding="utf-8") as f:
            content = f.read()
            print(content.rstrip("\r\n") * int(sys.argv[3]), end=" ")
    except FileNotFoundError:
        print("ファイルが見つかりませんでした")
    except Exception as e:
        print(f"予期しないエラーが発生しました : {e}")

if(sys.argv[1] == "replace-string"):
    try:
        with open(sys.argv[2], "r", encoding="utf-8") as f:
            content = f.read()
            rep = content.replace(sys.argv[3], sys.argv[4])
        with open(sys.argv[2], "w", encoding="utf-8") as f:
            f.write(rep)
    except FileNotFoundError:
        print("ファイルが見つかりませんでした")
    except Exception as e:
        print("予期しないエラーが発生しました")
