# TriFusion

数据集包含 12 个原始文本文件，解压后共 10,967,606,373 字节。

从 [TriFusion Dataset](https://github.com/ender180/TriFusion/releases/tag/dataset-v1) 把列出的归档及分卷下载到同一目录。将本仓库的 `restore.py` 和 `manifest.json` 放在同一目录，然后用 Python 3.11 或更高版本运行以下命令。解包需要支持 Zstandard 的 tar，例如 Windows 11 自带的 tar。

```powershell
python restore.py /path/to/downloads ./TriFusion-data
```

已登录 GitHub CLI 时，可用以下命令下载所有数据分卷。

```powershell
gh release download dataset-v1 --repo ender180/TriFusion --pattern '*.tar.zst*' --dir downloads
```

脚本会校验下载文件、合并分卷并按原目录解压，之后校验全部原始文件。请将输出路径设为一个尚未创建的目录。

| 归档 | 下载文件数 | 原始文件数 |
| --- | ---: | ---: |
| `Beauty_and_Personal_Care.tar.zst` | 7 | 3 |
| `CDs_and_Vinyl.tar.zst` | 4 | 3 |
| `Pet_Supplies.tar.zst` | 6 | 3 |
| `Software.tar.zst` | 2 | 3 |

[manifest.json](manifest.json) 记录了分卷、完整归档和原始文件的字节数及 SHA-256。
