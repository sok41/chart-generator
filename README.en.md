[日本語](README.md) | **English**

# Graph Maker

Paste data you have summarized in Google Sheets or Excel, and this tool turns it into chart images for reports and slides.
You do not need any programming knowledge: follow this README from top to bottom to install, start and check the tool.

> **Note:** The tool's screens and messages are in Japanese. In this README, on-screen labels are shown in Japanese followed by an English translation, for example 「読み込む」(Load).
> Everything runs on your own PC. Your data is not sent anywhere.

## 1. What you need

- A Windows 10 or 11 PC
- An internet connection (only for the first setup)
- The complete folder of this tool (the folder that contains this README)

## 2. Install Python

This tool runs on Python, a program runtime. If it is not installed yet, install it.

1. Open https://www.python.org/downloads/ in your browser.
2. Use the "Download Python 3.x.x" button to download the installer for Windows (3.11 or later).
3. Double-click the downloaded file to start the installer.
4. **On the first screen, make sure to check "Add python.exe to PATH" near the bottom.**
   If you do not check it, you cannot use `python` from the Command Prompt.
5. Click "Install Now" to install.
6. When it finishes, click "Close".

If another version of Python is already installed, you can keep it (3.11 or later works). If your version is older, install a newer version as well, following the steps above.

## 3. Check the Python installation

1. Press the Windows key, type "cmd" and open "Command Prompt".
2. Type the following commands one line at a time and press Enter.

   ```
   python --version
   ```

   ```
   pip --version
   ```

3. You are ready if you see something like the following (the version numbers may differ slightly).

   ```
   Python 3.11.8
   pip 23.3.1 from ...
   ```

### If it does not work

- **Nothing is shown, or you see "'python' is not recognized"**
  → The PATH setting has not taken effect. Close the Command Prompt and open it again. If this does not fix it, reinstall Python and make sure to check "Add python.exe to PATH".
- **The Microsoft Store opens**
  → Python may be disabled by Windows "App execution aliases". Open Settings → Apps → Advanced app settings → App execution aliases, and turn off "python.exe" and "python3.exe".
- **Use `py` instead of `python`**
  → On some PCs, `py --version` works instead of `python --version`. In that case, read `python` as `py` in the commands below.

## 4. Install the libraries

1. In the Command Prompt, move to this tool's folder (replace the folder path with your own).

2. Install all required libraries at once.

   ```
   pip install -r requirements.txt
   ```

3. When it finishes, the last line looks like this.

   ```
   Successfully installed streamlit-... plotly-... kaleido-... pandas-... openpyxl-...
   ```

### Optional: use a virtual environment (venv)

If you want to keep this tool separate from your other Python tools, you can create a dedicated environment.

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

From then on, run `.venv\Scripts\activate` before using `graph.bat` or any command in this folder.

## 5. Check the library installation

1. Check that the installed versions are shown with this command.

   ```
   pip show streamlit plotly kaleido pandas
   ```

2. Run this command. If it prints "OK", you are ready.

   ```
   python -c "import streamlit, plotly, kaleido, pandas; print('OK')"
   ```

## 6. Check image export

Chart images are exported with a library called Kaleido. Depending on its version, Kaleido may need Google Chrome in the background.

1. First, without installing anything else, start the tool as described in "8. Start and stop" and export one PNG image from the sample data.
2. If the image downloads correctly, nothing else is needed.
3. If an error about `Chrome` or `Kaleido` appears when creating the image, do one of the following.
   - Install Google Chrome on your PC (https://www.google.com/chrome/ ).
   - Run `pip install -U kaleido` in the Command Prompt to update to the latest version.

## 7. Add fonts

The tool is designed to use the "Noto Sans JP" font so that Japanese text in charts and screens is not garbled.

1. Go to https://fonts.google.com/noto/specimen/Noto+Sans+JP and download it with "Get font".
2. Extract the ZIP file and copy the `.ttf` files into this tool's `fonts/` folder.
3. If the standard Windows fonts "Yu Gothic" or "Meiryo" are installed, Japanese text is displayed correctly even without Noto Sans JP. Add Noto Sans JP if you want a more consistent look.

## 8. Start and stop

1. Open this tool's folder and double-click `graph.bat`.
2. A black window (Command Prompt) opens and checks Python and the libraries.
3. If there is no problem, your browser opens `http://localhost:8501` automatically (if it does not, type the address shown in the window into your browser).
4. **To stop the tool, close the black window that stays open.** Closing only the browser tab does not stop the program running in the background.

## 9. Basic usage

1. Open `samples/sample_yearly.tsv` in Notepad or Excel and copy its contents.
2. Paste it into the input box at the top of the tool and click 「読み込む」(Load).
3. The tool switches to the 「2. プレビュー」(2. Preview) tab and shows a preview of the table and the type of each column (number, text or year). To enter new data, go back to the 「1. データを入力」(1. Enter data) tab.
4. In 「グラフ設定」(Chart settings), choose a layout (one row, two rows stacked, two columns side by side, or 2×2). For each row, choose the chart type (see "Chart types" below), the X axis and the Y axis (series).
   - With more than one row, set each row in its own tab (top row, bottom row and so on). Adjust the arrangement with 「X軸を共有」(Share X axis), 「上段の高さ」(Top row height) and 「段の間隔」(Row spacing).
   - Series with very different scales (counts and cumulative counts, sales and profit, and so on) can be assigned to the right axis with 「右軸に表示する系列」(Series on the right axis).
   - In 「軸の詳細設定」(Advanced axis settings), you can set the following for each axis.
     - The axis that lists years or item names (the horizontal axis; the vertical axis for horizontal bars and comparison maps): axis title (for example, fiscal year), direction of the tick labels (horizontal, diagonal or vertical), and tick interval (2 shows every other label)
     - Number axes (left and right axes): axis title, minimum/maximum, tick interval, unit and number format
5. On the left side of 「スタイルとプレビュー」(Style and preview), change the series colors, text color, chart border color, gridline color and visibility (separately for the X and Y axes), font size, legend position and more. Changes appear immediately in the preview on the right.
   - In the colors tab, 「カラーパレット」(Color palette) lets you choose a color scheme in one step. 「配色」(Color schemes: standard, color-blind friendly, vivid, muted, pastel, monochrome) give each item a clearly different color. 「グラデーション」(Gradients: blue, green, orange, purple, red, gray and more) assign colors from dark to light to match the number of series, which suits stacked bars. After choosing a palette, you can still change the color of each series.
   - In the legend and labels tab, 「値ラベルを表示する段」(Rows that show value labels) turns value labels on or off for each row.
6. In 「画像出力」(Image export), set the width, height and scale (the default is 480×360 px, half the width of a Google Slides slide, at scale 2) and click 「PNG画像を作成」(Create PNG image). The actual output image is shown on the screen.
   - From 「サイズのプリセット」(Size presets), you can choose Google Slides (half or full width), PowerPoint (half or full width), 16:9 high resolution, A4 landscape, A4 portrait or square. Choosing one sets the width and height; typing the width or height directly switches to "Custom".
   - Right-click the image and choose "Save image as" to save it. Choose "Copy image" to paste it directly into Google Slides, Word or PowerPoint.
   - Use the 「ダウンロード」(Download) button to save it with the file name you specified.
   - Scale 2 doubles the number of pixels so that text does not look blurry after pasting. After pasting, shrink the image to half its size.

You can try the other samples in the `samples/` folder in the same way. For the chart that suits each one, see "Chart types" below.

### Tables with years across the first row (one row per series)

You can also paste tables like `samples/sample_sales_rows.tsv`, where years run across the first row and each row is a series such as "consolidated net sales" or "operating profit".
The tool detects this automatically and swaps rows and columns to make a chart with "X axis = year, series = each row".
If the detection is wrong, choose 「1行が1系列」(One row per series) or 「1列が1系列」(One column per series) manually in 「データの向き」(Data orientation) in the preview area.

### Chart types

| Chart type | Suitable data and uses | Tips | Sample to try |
| --- | --- | --- | --- |
| Bar (vertical and horizontal) | Counts by year, company rankings | In horizontal bars, the first row of the table appears at the top (good for rankings). | `sample_yearly.tsv`, `sample_ranking.tsv` |
| Stacked bar | Breakdown of each company's counts by field | Stacks the columns chosen in 「Y軸(系列)」(Y axis (series)). | `sample_cross.tsv` |
| 100% stacked bar | Share of each field per company | Shows each bar's total as 100% and displays the composition. | `sample_cross.tsv` |
| Line | Trends in counts, trends in sales and profit | Leaves space at the top so that value labels do not overlap the border. | `sample_sales_rows.tsv` |
| Bar + line | Counts (bars) with cumulative counts or ratios (lines) | Choose which series become lines in 「折れ線にする系列」(Series shown as lines). | `sample_yearly.tsv` |
| Pie and donut | Share by company or by region | Choose one 「項目の列」(Item column) and one 「値の列」(Value column). 「ドーナツにする」(Make donut) leaves the center empty. Colors can be changed for each item. | `sample_ranking.tsv` |
| Waterfall | Change in sales from the previous year, breakdown of the factors behind a change | In 「表の値の意味」(Meaning of the table values), choose 「各時点の水準」(Level at each point; the change from the previous year is calculated automatically) or 「増減量」(Amount of change). | `sample_sales_rows.tsv` |
| Pareto chart | How concentrated the total is in the top items (what share the top companies hold) | Sorts bars from largest to smallest and overlays the cumulative share as a line on the right axis. You can draw an 80% guide line. | `sample_ranking.tsv` |
| Bubble | Counts by year × field over time, cross tabulation of company × field | In 「行の項目の位置」(Position of row items), choose whether the table's row items (years or companies) go on the horizontal or vertical axis (horizontal by default). The chosen columns go on the other axis, and the counts become the size of the circles. For value label position, choose 「円の中央」(Center of the circle; the circle becomes semi-transparent with the number inside) or 「円の右横」(Right of the circle; the circle keeps its color with the number outside). Set 「バブルの大きさの基準」(Bubble size reference) to 「手動」(Manual) and enter a reference value, and a circle with that value gets the maximum diameter. Enter the same reference value in several charts, and the same count gives the same circle size, so the charts can be compared (「自動」(Auto) uses the maximum value in the data as the reference). | `sample_cross.tsv` |
| Heatmap | Cross tabulation of company × field or year × field | Set it up the same way as the bubble chart; counts are shown as color intensity (the default for 「行の項目の位置」(Position of row items) is the vertical axis). You can choose the color type, including colors for monochrome printing and color-blind friendly colors. | `sample_cross.tsv` |
| Treemap | Composition by level, such as major and minor categories | Choose the most detailed category column as 「項目の列」(Item column), and the category columns to its left in the table become the higher levels. Choose 「分類コードの先頭文字から自動作成」(Build automatically from the leading characters of the category code) to build levels from codes, such as A01B → A / A01 / A01B. | `sample_category.tsv` |
| Life cycle chart | Judging whether a market or field is in its growth, maturity or decline stage | Choose 「年の列」(Year column), 「件数(量)の列(縦軸)」(Count (volume) column, vertical axis) and 「参加数(企業数など)の列(横軸)」(Participants (number of companies, etc.) column, horizontal axis). Points are connected in order of year, and the last year is shown with an arrow. Moving toward the upper right suggests growth; moving back toward the lower left suggests decline. | `sample_lifecycle.tsv` |
| Comparison map | Comparing counts by item between two parties (for example, two companies) | Choose 「項目の列」(Item column) and the two columns to draw on the left and right. Horizontal bars extend left and right from a center line; for the same item, the larger side is dark and the smaller side is light (switch with 「多い方を濃い色で強調」(Highlight the larger side in a darker color)). You can also set the maximum of the left and right scales and the title of the horizontal axis. | `sample_compare.tsv` |

For bar, line and bar + line charts, 「右軸に表示する系列」(Series on the right axis) gives you a chart with left and right axes.
Chart types can be chosen for each row, so you can combine them, for example a bar chart in the top row and a Pareto chart in the bottom row.

## 10. Troubleshooting

| Symptom | Cause and solution |
| --- | --- |
| `ModuleNotFoundError: No module named 'streamlit'` or similar | The libraries are not installed. Run `pip install -r requirements.txt` as described in "4. Install the libraries". |
| `Port 8501 is already in use` | The tool is already running. Find and close the Command Prompt window that is still open, or restart your PC, then run `graph.bat` again. |
| `ImportError: cannot import name ...` right after updating the tool | The running tool still remembers the files from before the update. Close the Command Prompt window and start the tool again from `graph.bat` (reloading the browser is not enough). |
| Japanese text on the screen or in charts is garbled | Check "7. Add fonts". Also try updating your browser to the latest version. |
| An error occurs when creating a PNG image | See "6. Check image export" and try installing Google Chrome or running `pip install -U kaleido`. |
| The black window closes immediately after running `graph.bat` | Right-click `graph.bat` in the folder and choose "Edit" to check the file, or open the Command Prompt first, type the path to `graph.bat` directly to run it, and read the message that appears. |

## 11. How to update

The tool is updated on GitHub (https://github.com/sok41/chart-generator ). If you are using an older version on another PC, replace it with the latest version as follows.

### 11.0 Check the version you are using

The version is shown at the top right of the tool's screen (at the right end of "Graph Maker"), for example `v1.4.0`.
If it is older than the latest version in `CHANGELOG.md` (the change history) on GitHub, update with the steps below.
You can also check what changed in each version in `CHANGELOG.md`.

### 11.1 If you downloaded the tool as a ZIP file

1. Stop the running tool (close the Command Prompt window opened by `graph.bat`).
2. Open https://github.com/sok41/chart-generator in your browser, click the green "**Code**" button and choose "**Download ZIP**".
   You can also download the same ZIP file directly from this URL.

   ```
   https://github.com/sok41/chart-generator/archive/refs/heads/main.zip
   ```

3. Right-click the downloaded `chart-generator-main.zip` → "Properties" → at the bottom of the "General" tab, check "**Unblock**" and click "OK".
   (If you skip this, a warning that the publisher could not be verified appears every time you run `graph.bat`.)
4. Right-click the ZIP and choose "Extract All".
5. Rename the folder you have been using and keep it (for example, `chart-generator-main_old`). If the new folder works without problems, you can delete it later.
6. Put the extracted new folder where the old one was.
   If you added files yourself (styles saved in the `templates/` folder, your own data files and so on), copy them from the old folder to the new one.
7. Open the Command Prompt in the new folder and update the libraries. Updates may add or change libraries, so run this every time.

   ```
   pip install -r requirements.txt --upgrade
   ```

8. Double-click `graph.bat` to start the tool, then reload the page in your browser.

### 11.2 If you got the tool with Git

If you have Git installed and got the tool with `git clone`, run the following commands in the tool's folder.

```
git pull
pip install -r requirements.txt --upgrade
```

Then run `graph.bat` again.

### 11.3 If the tool does not work after updating

- If you replace the files without closing the running tool, the old files stay in use and errors such as `ImportError` may appear. Close the Command Prompt window, then start the tool again with `graph.bat` (reloading the browser is not enough).
- If `ModuleNotFoundError` appears, run `pip install -r requirements.txt --upgrade` from step 7.
