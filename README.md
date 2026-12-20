# 台北市 YouBike 2.0 定時爬蟲排程

定時抓取台北市 YouBike 2.0 即時開放資料（`youbike_immediate.json`），過濾營業中站點後寫入本機 SQLite 資料庫保存歷史紀錄。

## 功能特色

- 每 **3 分鐘**自動抓取台北市 YouBike 2.0 即時站點狀態。
- 僅保留營業中站點（`act == "1"`），並自動移除空值與重複資料。
- 寫入 `ubikeV2.db` 的 `taipei` 資料表，以 `(mday, updateTime, sno)` 作為複合主鍵並搭配 `INSERT OR IGNORE` 避免重複寫入。

## 資料預覽

> 本專案為背景排程爬蟲（無 GUI 介面），以下圖片為以唯讀方式讀取實際 `ubikeV2.db` 所產生的資料狀態與統計概覽。

### 資料庫狀態與最新寫入預覽
![資料庫狀態與最新寫入預覽](docs/screenshots/01-database-preview.png)

### 各行政區站點與時間軸統計概覽
![各行政區站點與時間軸統計概覽](docs/screenshots/02-data-overview.png)

## 專案結構

- `get_ubike.py`：YouBike 2.0 定時抓取與 SQLite 寫入主程式。
- `requirements.txt`：專案相依套件清單。

## 環境安裝

```bash
pip install -r requirements.txt
```

## 啟動方式

```bash
python get_ubike.py
```

程式啟動後會立即建立資料表並執行第一次抓取，之後每 3 分鐘自動更新一次；按 `Ctrl + C` 可中止排程。

## 資料表欄位（`taipei`）

| 欄位 | 型別 | 說明 |
| --- | --- | --- |
| `mday` | datetime | 資料更新時間 |
| `updateTime` | datetime | 平台更新時間 |
| `sarea` | text | 行政區 |
| `sno` | text | 站點代號 |
| `sna` | text | 站點名稱 |
| `ar` | text | 地址 |
| `latitude` / `longitude` | real | 緯度 / 經度 |
| `act` | text | 啟用狀態（`"1"` 為營運中） |
| `Quantity` | integer | 總停車格數 |
| `available_rent_bikes` | integer | 可借車輛數 |
| `available_return_bikes` | integer | 可還空位數 |

## 注意事項

- 本機累積的 `ubikeV2.db` 已透過 `.gitignore` 排除，不會提交至 Git 倉庫；建議定期另行備份。
- 建議在 `get_ubike.py` 所在目錄下執行，以免資料庫建立到其他工作目錄。
