from flask_restful import abort, Api, Resource #pip install flask-restful をインストール
from flask_cors import CORS # ここを追記 pip install -U flask-cors　をインストール
from flask import jsonify,make_response
from flask import Flask,render_template,request,redirect,url_for,send_from_directory,session
from jinja2 import FileSystemLoader
import os
import cx_Oracle
import psycopg2
import warnings
import pandas as pd
warnings.simplefilter('ignore')
import json
from datetime import datetime
from math import pi
from bokeh.models import ColumnDataSource, HoverTool
from bokeh.plotting import figure
from bokeh.transform import cumsum, factor_cmap
from math import pi
from bokeh.palettes import Category20c
from bokeh.models import ColumnDataSource
from bokeh.embed import components
from bokeh.layouts import row,column
from bokeh.models import NumeralTickFormatter
from decimal import Decimal
import math
from io import StringIO
import re
from bokeh.palettes import Category10
from bs4 import BeautifulSoup
from bokeh.models import FuncTickFormatter
from bokeh.models import HoverTool, CustomJSHover
import numeral 
import requests
from bokeh.models import DatetimeTickFormatter
from bokeh.models import HoverTool, DatetimeTickFormatter, NumeralTickFormatter, CrosshairTool


app = Flask(__name__)
app.jinja_loader = FileSystemLoader(
        os.path.join(os.path.abspath(os.path.dirname(__file__)), 'templates')
    )

api = Api(app)
CORS(app)

# apt_path='C:/Users/masaki_yoneno/Desktop/Nuxt3Project/smart_mat/assets/'
apt_path='C:/Users/OGU-55-SERVER1/Desktop/開発ソフト_米野/smart_mat/assets/'
class smart_mat_url(Resource,):
    def get(self,name):  
        if name=='データ所得':      
            # con = psycopg2.connect('dbname=app_01 host=10.201.230.54 user=tankei001 password=tankei001')
            con = psycopg2.connect('dbname=app_01 host=localhost user=tankei001 password=tankei001')
            cur = con.cursor()
            # データ取得
            cur.execute("SELECT * FROM b066_Smart_Mat WHERE make_date='{0}'  " .format('2025/05/29'))
            rows = cur.fetchall()

            # カラム名の取得
            colnames = [desc[0] for desc in cur.description]

            # JSONデータに変換
            json_data = []
            for row in rows:
                record = {}
                for key, value in zip(colnames, row):
                    # datetime型を文字列に変換
                    if isinstance(value, datetime):
                        record[key] = value.strftime('%Y-%m-%d %H:%M:%S')
                    else:
                        record[key] = value

                # deviceSerialNumbers の文字列をリストに戻す
                if 'deviceSerialNumbers' in record and isinstance(record['deviceSerialNumbers'], str):
                    record['deviceSerialNumbers'] = record['deviceSerialNumbers'].split(',') if record['deviceSerialNumbers'] else []

                json_data.append(record)

            # 出力（またはファイル保存）
            print(json.dumps(json_data, ensure_ascii=False, indent=2))

            cur.close()
            con.close()
            return jsonify(json_data)
        
        elif name=='日付データ所得':
            # con = psycopg2.connect('dbname=app_01 host=10.201.230.54 user=tankei001 password=tankei001')
            con = psycopg2.connect('dbname=app_01 host=localhost user=tankei001 password=tankei001')
            sql= ''' SELECT DISTINCT make_date FROM b066_smart_mat
                                                ORDER BY make_date DESC ''' 
            df=pd.read_sql(sql, con)           
            con.close()
            res_list=[]
            if len(df)>0:
                res_list=df['make_date'].values.tolist()

            return jsonify(res_list)
        
        elif name=='location_line_chart': 
            # con = psycopg2.connect('dbname=app_01 host=10.201.230.54 user=tankei001 password=tankei001')
            con = psycopg2.connect('dbname=app_01 host=localhost user=tankei001 password=tankei001')
            sql= ''' SELECT make_date,location, total_price FROM b066_smart_mat_location
                        WHERE location_id='1'
                        ORDER BY make_date ''' 
            df=pd.read_sql(sql, con)           
            con.close()

            # make_date を datetime に変換
            df["make_date"] = pd.to_datetime(df["make_date"])

            # -----------------------------
            # グラフ1：locationごとの推移
            # -----------------------------
            p1 = figure(title="【各工程別】仕掛かり金額推移", x_axis_type='datetime',tools="pan,wheel_zoom,box_zoom,reset", width=1200, height=400)
            colors = Category10[10]

            # # ✅ 凡例順を明示的に指定
            # display_order = ['CVD', '溝切', 'SP', 'ストア']

            # for i, loc in enumerate(display_order):
            #     group = df[df['location'] == loc].sort_values('make_date')
            #     source = ColumnDataSource(group)
            #     p1.line(x='make_date', y='total_price', source=source,
            #             legend_label=loc, color=colors[i % len(colors)], line_width=3, visible=False)

            for i, (loc, group) in enumerate(df.groupby('location')):
                source = ColumnDataSource(group.sort_values('make_date'))
                p1.line(x='make_date', y='total_price', source=source,
                        legend_label=loc, color=colors[i % len(colors)], line_width=3,visible=False)

            p1.legend.click_policy = "hide"
            p1.legend.location = "top_left"
            p1.toolbar.logo=None

            p1.yaxis.formatter = FuncTickFormatter(code="""
                let formatted = numeral(tick).format('0.0a');
                return formatted.slice(0, -1) + formatted.slice(-1).toUpperCase();
            """)

            hover1 = HoverTool(
                tooltips=[("Date", "@make_date{%F}"), ("金額", "@total_price{custom}")],
                formatters={
                    "@make_date": "datetime",
                    "@total_price": CustomJSHover(code="""
                        var formatted = numeral(value).format('0.0a');
                        return formatted.slice(0, -1) + formatted.slice(-1).toUpperCase();
                    """)
                }
            )
            p1.add_tools(hover1)

             # CrosshairTool （縦線を表示する用）
            crosshair = CrosshairTool(dimensions="height", line_color="gray", line_alpha=0.6)
            p1.add_tools(crosshair)

            # -----------------------------
            # グラフ2：日別の合計推移
            # -----------------------------
            # con = psycopg2.connect('dbname=app_01 host=10.201.230.54 user=tankei001 password=tankei001')
            con = psycopg2.connect('dbname=app_01 host=localhost user=tankei001 password=tankei001')
            sql= ''' SELECT make_date,total_amount FROM b066_smart_total_amount
                        ORDER BY make_date ''' 
            df_total=pd.read_sql(sql, con)           
            con.close()
            df_total["make_date"] = pd.to_datetime(df_total["make_date"])
           

            
            total_source = ColumnDataSource(df_total)

            p2 = figure(title="【全体合計】仕掛かり金額推移", x_axis_type='datetime',tools="pan,wheel_zoom,box_zoom,reset", width=1200, height=400, x_range=p1.x_range)

            p2.line(x='make_date', y='total_amount', source=total_source,
                    legend_label='合計', color='blue', line_width=5, line_dash='dashed')

            p2.legend.click_policy = "hide"
            p2.legend.location = "top_left"
            p2.toolbar.logo=None

            p2.yaxis.formatter = FuncTickFormatter(code="""
                let formatted = numeral(tick).format('0.0a');
                return formatted.slice(0, -1) + formatted.slice(-1).toUpperCase();
            """)

            hover2 = HoverTool(
                tooltips=[("Date", "@make_date{%F}"), ("金額", "@total_amount{custom}")],
                formatters={
                    "@make_date": "datetime",
                    "@total_amount": CustomJSHover(code="""
                        var formatted = numeral(value).format('0.0a');
                        return formatted.slice(0, -1) + formatted.slice(-1).toUpperCase();
                    """)
                },
                mode="vline",  # マウスのX位置に近い点にホバー
                attachment="vertical", # ← 表示位置を変更
            )
            p2.add_tools(hover2)

            # CrosshairTool （縦線を表示する用）
            crosshair2 = CrosshairTool(dimensions="height", line_color="gray", line_alpha=0.6)
            p2.add_tools(crosshair2)

            # -----------------------------
            # HTML部品として返す（scriptとdivをそれぞれリストで）
            # -----------------------------
            script, divs = components([p2,p1])  # 複数グラフに対応
            soup = BeautifulSoup(script, 'html.parser')
            script_content = soup.script.string

            return jsonify({'script': [script_content], 'div': divs})
        
        elif name=='最新情報所得': 
            #Web Apiで最新情報を所得
            url = "https://api.smartmat.io/v1/subscription/search"
            headers = {
                "X-Smartmat-Key": "628d4603-5e21-4461-85bf-387c028d4348",
                "Content-Type": "application/json"
            }
            #API 側がダウン・メンテナンス中の時の中断処理--------------------------------------------------------------
            try:
                # タイムアウトを 5 秒に設定（長すぎるとユーザーが待たされる）
                response = requests.get(url, headers=headers, timeout=5)
                response.raise_for_status()  # ステータスコードが 4xx/5xx なら例外を投げる
                data=response.json()
            except requests.exceptions.Timeout:
                return {"error": "SmartMat API の応答がタイムアウトしました"}, 504

            except requests.exceptions.ConnectionError:
                return {"error": "SmartMat API に接続できません。サーバーが停止中かもしれません"}, 503

            except requests.exceptions.HTTPError as e:
                return {"error": f"SmartMat API エラー: {e.response.status_code}"}, e.response.status_code

            except Exception as e:
                return {"error": f"予期しないエラー: {str(e)}"}, 500
            #API 側がダウン・メンテナンス中の時の中断処理--------------------------------------------------------------

            # 通常処理
            json_data=data.get("subscriptions", [])

            res_list=[]
            for record in json_data:
                id=record['id']#id    
                productCode=record['productCode']#製品コード    
                productTitle=record['productTitle']#品名    
                RemainingNumber = 0 if record['remainingNumber'] is None else record['remainingNumber']#在庫数の所得    
                triggerRemainingNumber=record['triggerRemainingNumber'] #しきい値1を所得    
                tags = 0 if record['tags'] is None else record['tags'][0]['value']#しきい値２を所得
                inventoryUnitPrice=record['inventoryUnitPrice']#単価
                inventoryPrice = 0 if record['inventoryPrice'] is None else record['inventoryPrice']#合計金額
                location = 'その他' if record['location'] is None else re.split(r'[ 　]',  record['location'])[0]
                res_list.append({
                    'id':id,
                    'productCode':productCode,
                    'productTitle':productTitle,
                    'RemainingNumber':RemainingNumber,
                    'triggerRemainingNumber':triggerRemainingNumber,
                    'tags':tags,
                    'inventoryUnitPrice':inventoryUnitPrice,
                    'inventoryPrice':inventoryPrice,
                    'location':location,
                })
            #データフレームに変換
            df = pd.DataFrame(res_list)
            # グループ化 & 合計
            result = (
                df.groupby(
                    ["productCode", "productTitle", "triggerRemainingNumber", "tags", "inventoryUnitPrice", "location"],
                    as_index=False
                ).agg({
                    "RemainingNumber": "sum",
                    "inventoryPrice": "sum"
                })
            )
            # 列順を変更
            result = result[[
                "productCode",
                "productTitle",
                "RemainingNumber",
                "triggerRemainingNumber",
                "tags",
                "inventoryUnitPrice",
                "inventoryPrice",
                "location"
            ]]

            res_list2=[]
            for i in result.values:
                res_list2.append({                    
                    'productCode':i[0],
                    'productTitle':i[1],
                    'RemainingNumber':i[2],
                    'triggerRemainingNumber':i[3],
                    'tags':i[4],
                    'inventoryUnitPrice':i[5],
                    'inventoryPrice':i[6],
                    'location':i[7],
                })  


            return jsonify(res_list2)
        
        elif name=='最新情報所得+発注更新': 
            #Web Apiで最新情報を所得
            url = "https://api.smartmat.io/v1/subscription/search"
            headers = {
                "X-Smartmat-Key": "628d4603-5e21-4461-85bf-387c028d4348",
                "Content-Type": "application/json"
            }
            #API 側がダウン・メンテナンス中の時の中断処理--------------------------------------------------------------
            try:
                # タイムアウトを 5 秒に設定（長すぎるとユーザーが待たされる）
                response = requests.get(url, headers=headers, timeout=5)
                response.raise_for_status()  # ステータスコードが 4xx/5xx なら例外を投げる
                data=response.json()
            except requests.exceptions.Timeout:
                return {"error": "SmartMat API の応答がタイムアウトしました"}, 504

            except requests.exceptions.ConnectionError:
                return {"error": "SmartMat API に接続できません。サーバーが停止中かもしれません"}, 503

            except requests.exceptions.HTTPError as e:
                return {"error": f"SmartMat API エラー: {e.response.status_code}"}, e.response.status_code

            except Exception as e:
                return {"error": f"予期しないエラー: {str(e)}"}, 500
            #API 側がダウン・メンテナンス中の時の中断処理--------------------------------------------------------------

            # 通常処理
            json_data=data.get("subscriptions", [])

            res_list=[]
            for record in json_data:
                id=record['id']#id    
                productCode=record['productCode']#製品コード    
                productTitle=record['productTitle']#品名    
                RemainingNumber = 0 if record['remainingNumber'] is None else record['remainingNumber']#在庫数の所得    
                triggerRemainingNumber=record['triggerRemainingNumber'] #しきい値1を所得    
                tags = 0 if record['tags'] is None else record['tags'][0]['value']#しきい値２を所得
                inventoryUnitPrice=record['inventoryUnitPrice']#単価
                inventoryPrice = 0 if record['inventoryPrice'] is None else record['inventoryPrice']#合計金額
                location = 'その他' if record['location'] is None else re.split(r'[ 　]',  record['location'])[0]
                res_list.append({
                    'id':id,
                    'productCode':productCode,
                    'productTitle':productTitle,
                    'RemainingNumber':RemainingNumber,
                    'triggerRemainingNumber':triggerRemainingNumber,
                    'tags':tags,
                    'inventoryUnitPrice':inventoryUnitPrice,
                    'inventoryPrice':inventoryPrice,
                    'location':location,
                })
            #データフレームに変換
            df = pd.DataFrame(res_list)
            # グループ化 & 合計
            result = (
                df.groupby(
                    ["productCode", "productTitle", "triggerRemainingNumber", "tags", "inventoryUnitPrice", "location"],
                    as_index=False
                ).agg({
                    "RemainingNumber": "sum",
                    "inventoryPrice": "sum"
                })
            )
            # 列順を変更
            result = result[[
                "productCode",
                "productTitle",
                "RemainingNumber",
                "triggerRemainingNumber",
                "tags",
                "inventoryUnitPrice",
                "inventoryPrice",
                "location"
            ]]
           

            #まなぶくんデータの所得-----------------------------------
            file_path = r"//jogfs01/dshare\珪製/【(珪製) IT PJ】/【スマートマット】/txt/最新版購買状況確認.txt"
            use_cols = [1, 2, 3, 7,9, 13, 14, 16, 17,52,58]
            # ファイルが存在するか確認
            if os.path.exists(file_path):
                # 更新日時を取得
                mtime = os.path.getmtime(file_path)
                updated_at = datetime.fromtimestamp(mtime)
                # フォーマット指定
                formatted = updated_at.strftime("%Y-%m-%d %H:%M")
                # print("更新日時:", formatted)
                
                df_manabu = pd.read_csv(
                    file_path, #取り込んだデータをパンダスで開く
                    encoding="cp932",
                    sep="\t",
                    usecols=use_cols,
                    dtype={7: str},       # ← インデックス指定で文字型に
                    on_bad_lines='skip'   # ← 不正行スキップ（必要なら）
                )
                df_manabu=df_manabu.fillna('')
                df_manabu = df_manabu[df_manabu['発注状態'] != '完納'] #発注状態から完納を除く
            else:
                # 空の DataFrame を作成（列名はインデックス番号を文字列化しておく）
                df_manabu = pd.DataFrame(columns=[str(c) for c in use_cols])
            
            #納期管理開示.xlsをパンダスで開く------------------------------------------
            use_cols = [0, 7]
            df_kaiji = pd.read_excel('//jogfs01/Dshare/購買\guest/開示データ/納期関係/納期管理開示.xls'
                ,header=1, usecols=use_cols,)
            df_kaiji=df_kaiji.fillna('')

            #品目コードから購買発注番号を所得-------------------------------------------
            # 「購買発注番号」の次に「品目コード2（空）」を追加
            col_index = df_manabu.columns.get_loc("購買発注番号")
            df_manabu.insert(col_index + 1, "購買発注番号2", "")

            # ① df_kaiji から $数値$ 抜き出し
            df_kaiji["番号抽出"] = df_kaiji["メーカー名_型式"].str.extract(r"\$(\d+)\$")

            # ② 各行をループして条件を確認しながら処理
            for idx, row in df_manabu.iterrows():
                品目コード = str(row["品目コード"])

                # 条件1: 品目コードが62で始まり、7文字目が1または3
                if (
                    len(品目コード) >= 7 and
                    品目コード[0] == "6" and
                    品目コード[1] == "2" and
                    品目コード[6] in ["1", "3"]
                ):
                    # 購買発注番号の先頭0を除去
                    発注番号 = str(row["購買発注番号"]).lstrip("0")

                    # df_kaijiの$番号$と一致する行を探す
                    matched = df_kaiji[df_kaiji["番号抽出"] == 発注番号]

                    if not matched.empty:
                        注文番号 = matched.iloc[0]["注文番号"]
                        注文番号_前半 = 注文番号.split("-")[0]
                        df_manabu.at[idx, "購買発注番号2"] = 注文番号_前半

            #スマートマットデータとまなぶくんデータをヒモ付ける（横に連結）-----------------------------
            # df_manabu に productCode列を追加（名前合わせ）
            df_manabu = df_manabu.rename(columns={"品目コード": "productCode"})
            # result に df_manabu を横方向で結合
            merged = result.merge(df_manabu, on="productCode", how="left")
            merged=merged.fillna('-')

            res_list2=[]
            for i in merged.values:
                res_list2.append({                    
                    'productCode':i[0],
                    'productTitle':i[1],
                    'RemainingNumber':i[2],
                    'triggerRemainingNumber':i[3],
                    'tags':i[4],
                    'inventoryUnitPrice':i[5],
                    'inventoryPrice':i[6],
                    'location':i[7],
                    #まなぶくんデータ
                    '登録状態':i[8],
                    '発注状態':i[9],
                    '購買登録日':i[10],
                    '購買発注番号':i[11],
                    '購買発注番号2':i[12],                   
                    '依頼数量':i[13],
                    '数量単位':i[14],
                    '希望納期':i[15],
                    '納期回答':i[16],
                    '確定取引先':i[17],
                    '社内連絡事項':i[18],
                }) 

            return jsonify(res_list2,{"更新日": formatted})
        
        elif name=='最新情報所得+発注更新2': 
            #Web Apiで最新情報を所得
            url = "https://api.smartmat.io/v1/subscription/search"
            headers = {
                "X-Smartmat-Key": "628d4603-5e21-4461-85bf-387c028d4348",
                "Content-Type": "application/json"
            }
            #API 側がダウン・メンテナンス中の時の中断処理--------------------------------------------------------------
            try:
                # タイムアウトを 5 秒に設定（長すぎるとユーザーが待たされる）
                response = requests.get(url, headers=headers, timeout=5)
                response.raise_for_status()  # ステータスコードが 4xx/5xx なら例外を投げる
                data=response.json()
            except requests.exceptions.Timeout:
                return {"error": "SmartMat API の応答がタイムアウトしました"}, 504

            except requests.exceptions.ConnectionError:
                return {"error": "SmartMat API に接続できません。サーバーが停止中かもしれません"}, 503

            except requests.exceptions.HTTPError as e:
                return {"error": f"SmartMat API エラー: {e.response.status_code}"}, e.response.status_code

            except Exception as e:
                return {"error": f"予期しないエラー: {str(e)}"}, 500
            #API 側がダウン・メンテナンス中の時の中断処理--------------------------------------------------------------

            # 通常処理
            json_data=data.get("subscriptions", [])

            res_list=[]
            for record in json_data:
                id=record['id']#id    
                productCode=record['productCode']#製品コード    
                productTitle=record['productTitle']#品名    
                RemainingNumber = 0 if record['remainingNumber'] is None else record['remainingNumber']#在庫数の所得    
                triggerRemainingNumber=record['triggerRemainingNumber'] #しきい値1を所得    
                tags = 0 if record['tags'] is None else record['tags'][0]['value']#しきい値２を所得
                inventoryUnitPrice=record['inventoryUnitPrice']#単価
                inventoryPrice = 0 if record['inventoryPrice'] is None else record['inventoryPrice']#合計金額
                location = 'その他' if record['location'] is None else re.split(r'[ 　]',  record['location'])[0]
                res_list.append({
                    'id':id,
                    'productCode':productCode,
                    'productTitle':productTitle,
                    'RemainingNumber':RemainingNumber,
                    'triggerRemainingNumber':triggerRemainingNumber,
                    'tags':tags,
                    'inventoryUnitPrice':inventoryUnitPrice,
                    'inventoryPrice':inventoryPrice,
                    'location':location,
                })
            #データフレームに変換
            df = pd.DataFrame(res_list)
            # グループ化 & 合計
            result = (
                df.groupby(
                    ["productCode", "productTitle", "triggerRemainingNumber", "tags", "inventoryUnitPrice", "location"],
                    as_index=False
                ).agg({
                    "RemainingNumber": "sum",
                    "inventoryPrice": "sum"
                })
            )
            # 列順を変更
            result = result[[
                "productCode",
                "productTitle",
                "RemainingNumber",
                "triggerRemainingNumber",
                "tags",
                "inventoryUnitPrice",
                "inventoryPrice",
                "location"
            ]]
           

            #まなぶくんデータの所得-----------------------------------
            file_path = r"//jogfs01/dshare\珪製/【(珪製) IT PJ】/【スマートマット】/txt/最新版購買状況確認.txt"
            use_cols = [1, 2, 3, 7,9, 13, 14, 16, 17,52,58]
            # ファイルが存在するか確認
            if os.path.exists(file_path):
                # 更新日時を取得
                mtime = os.path.getmtime(file_path)
                updated_at = datetime.fromtimestamp(mtime)
                # フォーマット指定
                formatted = updated_at.strftime("%Y-%m-%d %H:%M")
                # print("更新日時:", formatted)
                
                df_manabu = pd.read_csv(
                    file_path, #取り込んだデータをパンダスで開く
                    encoding="cp932",
                    sep="\t",
                    usecols=use_cols,
                    dtype={7: str},       # ← インデックス指定で文字型に
                    on_bad_lines='skip'   # ← 不正行スキップ（必要なら）
                )
                df_manabu=df_manabu.fillna('')
                df_manabu = df_manabu[df_manabu['発注状態'] != '完納'] #発注状態から完納を除く
            else:
                # 空の DataFrame を作成（列名はインデックス番号を文字列化しておく）
                df_manabu = pd.DataFrame(columns=[str(c) for c in use_cols])
            
            #納期管理開示.xlsをパンダスで開く------------------------------------------
            use_cols = [0, 7]
            df_kaiji = pd.read_excel('//jogfs01/Dshare/購買\guest/開示データ/納期関係/納期管理開示.xls'
                ,header=1, usecols=use_cols,)
            df_kaiji=df_kaiji.fillna('')

            #品目コードから購買発注番号を所得-------------------------------------------
            # 「購買発注番号」の次に「品目コード2（空）」を追加
            col_index = df_manabu.columns.get_loc("購買発注番号")
            df_manabu.insert(col_index + 1, "購買発注番号2", "")

            # ① df_kaiji から $数値$ 抜き出し
            df_kaiji["番号抽出"] = df_kaiji["メーカー名_型式"].str.extract(r"\$(\d+)\$")

            # ② 各行をループして条件を確認しながら処理
            for idx, row in df_manabu.iterrows():
                品目コード = str(row["品目コード"])

                # 条件1: 品目コードが62で始まり、7文字目が1または3
                if (
                    len(品目コード) >= 7 and
                    品目コード[0] == "6" and
                    品目コード[1] == "2" and
                    品目コード[6] in ["1", "3"]
                ):
                    # 購買発注番号の先頭0を除去
                    発注番号 = str(row["購買発注番号"]).lstrip("0")

                    # df_kaijiの$番号$と一致する行を探す
                    matched = df_kaiji[df_kaiji["番号抽出"] == 発注番号]

                    if not matched.empty:
                        注文番号 = matched.iloc[0]["注文番号"]
                        注文番号_前半 = 注文番号.split("-")[0]
                        df_manabu.at[idx, "購買発注番号2"] = 注文番号_前半
            
            #スマートマットデータとまなぶくんデータをヒモ付ける（横に連結）-----------------------------
                # #品目コードでグループ化 & 合計を所得-------------------------
            manabu_sum=(
                df_manabu.groupby(
                    ["品目コード", "数量単位"],
                    as_index=False
                )
                .agg({
                    "依頼数量": "sum"
                })
            )
            # df_manabu に productCode列を追加（名前合わせ）
            manabu_sum = manabu_sum.rename(columns={"品目コード": "productCode"})
            # result に df_manabu を横方向で結合
            merged = result.merge(manabu_sum, on="productCode", how="left")
            merged=merged.fillna('-')

            res_list2=[]
            for i in merged.values:
                res_list2.append({                    
                    'productCode':i[0],
                    'productTitle':i[1],
                    'RemainingNumber':i[2],
                    'triggerRemainingNumber':i[3],
                    'tags':i[4],
                    'inventoryUnitPrice':i[5],
                    'inventoryPrice':i[6],
                    'location':i[7],
                    #まなぶくんデータ
                    '数量単位':i[8],                             
                    '依頼数量':i[9],
                }) 

            #まなぶくんデータも作成
            res_list3=[]
            for i in df_manabu.values:
                res_list3.append({
                    '登録状態':i[0],
                    '発注状態':i[1],
                    '購買登録日':i[2],
                    '購買発注番号':i[3],
                    '購買発注番号2':i[4], 
                    '品目コード':i[5],                       
                    '依頼数量':i[6],
                    '数量単位':i[7],
                    '希望納期':i[8],
                    '納期回答':i[9],
                    '確定取引先':i[10],
                    '社内連絡事項':i[11],
                })

            return jsonify(res_list2,res_list3,{"更新日": formatted})
        
        elif name=='各メール所得': 
            # con = psycopg2.connect('dbname=app_01 host=10.201.230.54 user=tankei001 password=tankei001')
            con = psycopg2.connect('dbname=app_01 host=localhost user=tankei001 password=tankei001')
            sql= ''' SELECT location, address , send_flag FROM b066_smart_mat_address
                        ORDER BY location ''' 
            df=pd.read_sql(sql, con) 
            df=df.fillna('')          
            con.close()

            res_list=[]
            for i in df.values:
                res_list.append({                    
                    'location':i[0],
                    'address':i[1],
                    'send_flag': bool(i[2])  # True/False に変換
                })  

            return jsonify(res_list)
    
    def post(self,name):
        if name=='ロケーション別グラフ作成':
            date = request.form['date'] 
            # date = '2025/05/27' 
            # con = psycopg2.connect('dbname=app_01 host=10.201.230.54 user=tankei001 password=tankei001')
            con = psycopg2.connect('dbname=app_01 host=localhost user=tankei001 password=tankei001')
            cur = con.cursor()
            # データ取得
            cur.execute("SELECT * FROM b066_Smart_Mat WHERE make_date='{0}'  AND deviceSerialNumbers<>'' " .format(date))
            rows = cur.fetchall()

            # カラム名の取得
            colnames = [desc[0] for desc in cur.description]

            # JSONデータに変換
            json_data = []
            for row in rows:
                record = {}
                for key, value in zip(colnames, row):
                    # datetime型を文字列に変換
                    if isinstance(value, datetime):
                        record[key] = value.strftime('%Y-%m-%d %H:%M:%S')
                    else:
                        record[key] = value
                # deviceSerialNumbers の文字列をリストに戻す
                if 'deviceSerialNumbers' in record and isinstance(record['deviceSerialNumbers'], str):
                    record['deviceSerialNumbers'] = record['deviceSerialNumbers'].split(',') if record['deviceSerialNumbers'] else []
                json_data.append(record)

            cur.close()
            con.close()

            #グラフを作成-----------------
            df = pd.DataFrame(json_data)
            df['total_price'] = df['remainingnumber'] * df['inventoryunitprice']
            grouped = df.groupby('location')['total_price'].sum().reset_index()
            grand_total = grouped['total_price'].sum()
            # 小数点以下を切り捨て
            grand_total = math.floor(grand_total)

            # --- 各ロケーションの棒グラフ ---
            locations = grouped['location'].tolist()
            totals = grouped['total_price'].tolist()
            source_bar = ColumnDataSource(data=dict(locations=locations, totals=totals))


            # --- ドーナツチャート（円グラフ） ---
            # 各locationの割合
            data = grouped.copy()
            # data['angle'] = data['total_price'] / grand_total * Decimal(str(pi)) * 2
            data['angle'] = data['total_price'] / grand_total * pi * 2
            palette_base = Category20c[20]
            color_palette = (palette_base * ((len(locations) // len(palette_base)) + 1))[:len(locations)]
            fill_color=factor_cmap('locations', palette=color_palette, factors=locations)
            data['color'] = color_palette


            source_donut = ColumnDataSource(data)

            p1 = figure(height=300,  width=700, title=f"全体在庫金額合計：{grand_total:,.0f} 円", toolbar_location=None,
                        tools="hover", tooltips="@location: @total_price{0,0} 円", x_range=(-0.5, 1.0))

            p1.wedge(x=0, y=1, radius=0.3,
                    start_angle=cumsum('angle', include_zero=True), end_angle=cumsum('angle'),
                    line_color="white", fill_color='color', legend_field='location', source=source_donut)

           
            p1.legend.label_text_font_size = "8pt"
            p1.axis.visible = False
            p1.grid.grid_line_color = None


            p2 = figure(x_range=locations, height=250,  width=700, title="ロケーション別 在庫金額", toolbar_location=None)

            p2.vbar(
                x='locations',
                top='totals',
                width=0.9,
                source=source_bar,
                fill_color=factor_cmap('locations', palette=color_palette, factors=locations)
            )

            p2.add_tools(HoverTool(
                tooltips=[("Location", "@locations"), ("Total", "@totals{0,0} 円")]
            ))

            p2.xgrid.grid_line_color = None
            p2.y_range.start = 0
            p2.xaxis.major_label_orientation = pi / 4  # 斜め表示で見やすく
            p2.yaxis[0].formatter = NumeralTickFormatter(format="0,0")

            #日付毎の仕掛かり金額の折れ線グラフの作成--------------
            # con = psycopg2.connect('dbname=app_01 host=10.201.230.54 user=tankei001 password=tankei001')
            con = psycopg2.connect('dbname=app_01 host=localhost user=tankei001 password=tankei001')
            sql = ''' SELECT make_date, total_amount FROM b066_Smart_total_amount ORDER BY make_date ASC '''
            df_line = pd.read_sql(sql, con)           
            con.close()

            # 日付を datetime 型に変換
            df_line['make_date'] = pd.to_datetime(df_line['make_date'])

            days = df_line['make_date'].tolist()
            amount = df_line['total_amount'].tolist()
            source_line = ColumnDataSource(data=dict(days=days, amount=amount))

            # x_axis_type="datetime" に変更
            p3 = figure(x_axis_type="datetime", height=250, width=700,
                        title="在庫金額推移", toolbar_location=None)

            line = p3.line(x='days', y='amount', source=source_line, line_width=3, line_color="blue")
            # p3.circle(x='days', y='amount', source=source_line, size=8, fill_color="blue", line_color="blue")

            # HoverTool （データ表示用）
            hover = HoverTool(
                tooltips=[
                    ("日付", "@days{%F}"),
                    ("金額", "@amount{0,0} 円")
                ],
                formatters={"@days": "datetime"},
                mode="vline",  # マウスのX位置に近い点にホバー
                attachment="vertical", # ← 表示位置を変更
            )

            p3.add_tools(hover)

            # CrosshairTool （縦線を表示する用）
            crosshair = CrosshairTool(dimensions="height", line_color="gray", line_alpha=0.6)
            p3.add_tools(crosshair)

            # 軸やフォーマット設定
            p3.xgrid.grid_line_color = None
            p3.y_range.start = 0
            p3.yaxis[0].formatter = NumeralTickFormatter(format="0,0")
            p3.xaxis.formatter = DatetimeTickFormatter(days="%m/%d", months="%Y-%m", years="%Y")
            p3.xaxis.major_label_orientation = pi / 4
         

            script, div = components(column(p1,p2,p3), wrap_script=False)

            return jsonify({'div': div, 'script': script})
        
        elif name=='班別グラフ作成':
            date = request.form['date'] 
            # date = '2025/05/27' 
            # con = psycopg2.connect('dbname=app_01 host=10.201.230.54 user=tankei001 password=tankei001')
            con = psycopg2.connect('dbname=app_01 host=localhost user=tankei001 password=tankei001')
            cur = con.cursor()
            # データ取得
            cur.execute("SELECT * FROM b066_Smart_Mat WHERE make_date='{0}' AND deviceSerialNumbers<>'' " .format(date))
            rows = cur.fetchall()

            # カラム名の取得
            colnames = [desc[0] for desc in cur.description]

            # JSONデータに変換
            json_data = []
            for row in rows:
                record = {}
                for key, value in zip(colnames, row):
                    # datetime型を文字列に変換
                    if isinstance(value, datetime):
                        record[key] = value.strftime('%Y-%m-%d %H:%M:%S')
                    else:
                        record[key] = value
                # deviceSerialNumbers の文字列をリストに戻す
                if 'deviceSerialNumbers' in record and isinstance(record['deviceSerialNumbers'], str):
                    record['deviceSerialNumbers'] = record['deviceSerialNumbers'].split(',') if record['deviceSerialNumbers'] else []
                json_data.append(record)

            cur.close()
            con.close()
            

            #グラフを作成-----------------
            df = pd.DataFrame(json_data)
            df['total_price'] = df['remainingnumber'] * df['inventoryunitprice']
            grouped = df.groupby('location2')['total_price'].sum().reset_index()
            grand_total = grouped['total_price'].sum()
            # 小数点以下を切り捨て
            grand_total = math.floor(grand_total)
           

            # --- 各ロケーションの棒グラフ ---
            locations = grouped['location2'].tolist()
            totals = grouped['total_price'].tolist()
            source_bar = ColumnDataSource(data=dict(locations=locations, totals=totals))


            # --- ドーナツチャート（円グラフ） ---
            # 各locationの割合
            data = grouped.copy()
            # data['angle'] = data['total_price'] / grand_total * Decimal(str(pi)) * 2
            data['angle'] = data['total_price'] / grand_total * pi * 2
            palette_base = Category20c[20]
            color_palette = (palette_base * ((len(locations) // len(palette_base)) + 1))[:len(locations)]
            fill_color=factor_cmap('locations', palette=color_palette, factors=locations)
            data['color'] = color_palette


            source_donut = ColumnDataSource(data)

            p1 = figure(height=300,  width=700, title=f"全体在庫金額合計：{grand_total:,.0f} 円", toolbar_location=None,
                        tools="hover", tooltips="@location2: @total_price{0,0} 円", x_range=(-0.5, 1.0))

            p1.wedge(x=0, y=1, radius=0.3,
                    start_angle=cumsum('angle', include_zero=True), end_angle=cumsum('angle'),
                    line_color="white", fill_color='color', legend_field='location2', source=source_donut)

           
            p1.legend.label_text_font_size = "8pt"
            p1.axis.visible = False
            p1.grid.grid_line_color = None


            p2 = figure(x_range=locations, height=250,  width=700, title="班別 在庫金額", toolbar_location=None)

            p2.vbar(
                x='locations',
                top='totals',
                width=0.9,
                source=source_bar,
                fill_color=factor_cmap('locations', palette=color_palette, factors=locations)
            )

            p2.add_tools(HoverTool(
                tooltips=[("Location", "@locations"), ("Total", "@totals{0,0} 円")]
            ))

            p2.xgrid.grid_line_color = None
            p2.y_range.start = 0
            p2.xaxis.major_label_orientation = pi / 4  # 斜め表示で見やすく
            p2.yaxis[0].formatter = NumeralTickFormatter(format="0,0")

            #日付毎の仕掛かり金額の折れ線グラフの作成--------------
            # con = psycopg2.connect('dbname=app_01 host=10.201.230.54 user=tankei001 password=tankei001')
            con = psycopg2.connect('dbname=app_01 host=localhost user=tankei001 password=tankei001')
            sql=''' SELECT make_date, total_amount FROM b066_Smart_total_amount  ORDER BY make_date ASC '''
            df_line=pd.read_sql(sql, con)           
            con.close()
            # 日付を datetime 型に変換
            df_line['make_date'] = pd.to_datetime(df_line['make_date'])

            days = df_line['make_date'].tolist()
            amount = df_line['total_amount'].tolist()
            source_line = ColumnDataSource(data=dict(days=days, amount=amount))

            # x_axis_type="datetime" に変更
            p3 = figure(x_axis_type="datetime", height=250, width=700,
                        title="在庫金額推移", toolbar_location=None)

            line = p3.line(x='days', y='amount', source=source_line, line_width=3, line_color="blue")
            # p3.circle(x='days', y='amount', source=source_line, size=8, fill_color="blue", line_color="blue")

            # HoverTool （データ表示用）
            hover = HoverTool(
                tooltips=[
                    ("日付", "@days{%F}"),
                    ("金額", "@amount{0,0} 円")
                ],
                formatters={"@days": "datetime"},
                mode="vline",  # マウスのX位置に近い点にホバー
                attachment="vertical", # ← 表示位置を変更
            )

            p3.add_tools(hover)

            # CrosshairTool （縦線を表示する用）
            crosshair = CrosshairTool(dimensions="height", line_color="gray", line_alpha=0.6)
            p3.add_tools(crosshair)

            # 軸やフォーマット設定
            p3.xgrid.grid_line_color = None
            p3.y_range.start = 0
            p3.yaxis[0].formatter = NumeralTickFormatter(format="0,0")
            p3.xaxis.formatter = DatetimeTickFormatter(days="%m/%d", months="%Y-%m", years="%Y")
            p3.xaxis.major_label_orientation = pi / 4

            script, div = components(column(p1,p2,p3), wrap_script=False)

            return jsonify({'div': div, 'script': script})
        

        elif name=='ロケーションデータ所得': 
            date = request.form['date']     
            print(date)
            # con = psycopg2.connect('dbname=app_01 host=10.201.230.54 user=tankei001 password=tankei001')
            con = psycopg2.connect('dbname=app_01 host=localhost user=tankei001 password=tankei001')
            cur = con.cursor()
            # データ取得
            cur.execute("SELECT * FROM b066_Smart_Mat WHERE make_date='{0}' AND deviceSerialNumbers<>'' ORDER BY stock_id DESC" .format(date))
            rows = cur.fetchall()

            # カラム名の取得
            colnames = [desc[0] for desc in cur.description]

            # JSONデータに変換
            json_data = []
            for row in rows:
                record = {}
                for key, value in zip(colnames, row):
                    # datetime型を文字列に変換
                    if isinstance(value, datetime):
                        record[key] = value.strftime('%Y-%m-%d %H:%M:%S')
                    else:
                        record[key] = value

                # deviceSerialNumbers の文字列をリストに戻す
                if 'deviceSerialNumbers' in record and isinstance(record['deviceSerialNumbers'], str):
                    record['deviceSerialNumbers'] = record['deviceSerialNumbers'].split(',') if record['deviceSerialNumbers'] else []

                json_data.append(record)

            cur.close()
            con.close()
            return jsonify(json_data)
        
        elif name=='ロケーションデータ所得2': 
            date = request.form['date'] 
            locations=request.form['locations']    
            # print(locations)
            # con = psycopg2.connect('dbname=app_01 host=10.201.230.54 user=tankei001 password=tankei001')
            con = psycopg2.connect('dbname=app_01 host=localhost user=tankei001 password=tankei001')
            cur = con.cursor()
            # データ取得
            cur.execute("SELECT * FROM b066_Smart_Mat WHERE make_date='{0}' AND deviceSerialNumbers<>'' " .format(date))
            rows = cur.fetchall()

            # カラム名の取得
            colnames = [desc[0] for desc in cur.description]

            # JSONデータに変換
            json_data = []
            for row in rows:
                record = {}
                for key, value in zip(colnames, row):
                    # datetime型を文字列に変換
                    if isinstance(value, datetime):
                        record[key] = value.strftime('%Y-%m-%d %H:%M:%S')
                    else:
                        record[key] = value

                # deviceSerialNumbers の文字列をリストに戻す
                if 'deviceSerialNumbers' in record and isinstance(record['deviceSerialNumbers'], str):
                    record['deviceSerialNumbers'] = record['deviceSerialNumbers'].split(',') if record['deviceSerialNumbers'] else []

                json_data.append(record)

            cur.close()
            con.close()
            df = pd.DataFrame(json_data)
            # # 計算用の列を追加（NaNは自動で無視される）
            df['total_price'] = df['remainingnumber'] * df['inventoryunitprice']
            # location列をスペースで分割して最初の要素をlocation2にする（全角・半角スペース対応）
            df['location2'] = df['location'].str.split(r'\s+', expand=True)[0]
            #辞書型に変換
            result_dict=[]
            if locations=='ロケーション別':
                result = df.groupby('location')['total_price'].sum().reset_index()                
                for i in result.values:
                    result_dict.append({
                        'location':i[0],
                        'price':i[1]
                    })
            elif locations=='班別':
                #辞書型に変換
                result2 = df.groupby('location2')['total_price'].sum().reset_index()
                for i in result2.values:
                    result_dict.append({
                        'location':i[0],
                        'price':i[1]
                    })

            return jsonify(result_dict)
        
        
        
        
        elif name=='upload': 
            if 'file' not in request.files:
                return jsonify({'error': 'ファイルがありません'}), 400

            file = request.files['file']
            content = file.read().decode('cp932')  # ファイル内容を読み込み（例: cp932）

            #取り込んだまなぶくんのデータをパンダスに取込-----------------------------------
            use_cols = [1, 2, 3, 7,9, 13, 14, 16, 17,52,58]

            df = pd.read_csv(
                StringIO(content), #取り込んだデータをパンダスで開く
                encoding="cp932",
                sep="\t",
                usecols=use_cols,
                dtype={7: str},       # ← インデックス指定で文字型に
                on_bad_lines='skip'   # ← 不正行スキップ（必要なら）
            )
            df=df.fillna('')
            df = df[df['発注状態'] != '完納'] #発注状態から完納を除く
            #納期管理開示.xlsをパンダスで開く------------------------------------------
            use_cols = [0, 7]
            df_kaiji = pd.read_excel('//jogfs01/Dshare/購買\guest/開示データ/納期関係/納期管理開示.xls'
                ,header=1, usecols=use_cols,)
            df_kaiji=df_kaiji.fillna('')

            #品目コードから購買発注番号を所得-------------------------------------------
            # 「購買発注番号」の次に「品目コード2（空）」を追加
            col_index = df.columns.get_loc("購買発注番号")
            df.insert(col_index + 1, "購買発注番号2", "")

            # ① df_kaiji から $数値$ 抜き出し
            df_kaiji["番号抽出"] = df_kaiji["メーカー名_型式"].str.extract(r"\$(\d+)\$")

            # ② 各行をループして条件を確認しながら処理
            for idx, row in df.iterrows():
                品目コード = str(row["品目コード"])
                
                # 条件1: 品目コードが62で始まり、7文字目が1または3
                if (
                    len(品目コード) >= 7 and
                    品目コード[0] == "6" and
                    品目コード[1] == "2" and
                    品目コード[6] in ["1", "3"]
                ):
                    # 購買発注番号の先頭0を除去
                    発注番号 = str(row["購買発注番号"]).lstrip("0")
                    
                    # df_kaijiの$番号$と一致する行を探す
                    matched = df_kaiji[df_kaiji["番号抽出"] == 発注番号]
                    
                    if not matched.empty:
                        注文番号 = matched.iloc[0]["注文番号"]
                        注文番号_前半 = 注文番号.split("-")[0]
                        df.at[idx, "購買発注番号2"] = 注文番号_前半


            res_json=[] 
            for i in df.values:
                res_json.append({
                  '登録状態':i[0],
                  '発注状態':i[1],
                  '購買登録日':i[2],
                  '購買発注番号':i[3],
                  '購買発注番号2':i[4],
                  '品目コード':i[5],
                  '依頼数量':i[6],
                  '数量単位':i[7],
                  '希望納期':i[8],
                  '納期回答':i[9],
                  '確定取引先':i[10],
                  '社内連絡事項':i[11],

                })         
            # print(res_json)
            return jsonify(res_json)
        
        
        
        elif name=='まなぶくんデータと結合': 
            if 'file' not in request.files:
                return jsonify({'error': 'ファイルがありません'}), 400

            file = request.files['file']
            content = file.read().decode('cp932')  # ファイル内容を読み込み（例: cp932）

            list_data = request.form['list_data']
            list_data=json.loads(list_data)
            #所得したlist_dataの行数を所得
            rows = len(list_data)
            cols = len(list_data[0]) if rows > 0 else 0 # 列数（キー数）
            # print(cols)
            if cols==8 : #行数が８の時のみ実行                
                #スマートマットデータ
                result = pd.DataFrame(list_data ,
                columns=["productCode", "productTitle","RemainingNumber", "triggerRemainingNumber","tags", "inventoryUnitPrice","inventoryPrice", "location" ]
                    )
                # print(result)
                #まなぶくんデータの所得-----------------------------------
                use_cols = [1, 2, 3, 7,9, 13, 14, 16, 17,52,58]
                df_manabu = pd.read_csv(
                    StringIO(content), #取り込んだデータをパンダスで開く
                    encoding="cp932",
                    sep="\t",
                    usecols=use_cols,
                    dtype={7: str},       # ← インデックス指定で文字型に
                    on_bad_lines='skip'   # ← 不正行スキップ（必要なら）
                )
                df_manabu=df_manabu.fillna('')
                df_manabu = df_manabu[df_manabu['発注状態'] != '完納'] #発注状態から完納を除く
                #納期管理開示.xlsをパンダスで開く------------------------------------------
                use_cols = [0, 7]
                df_kaiji = pd.read_excel('//jogfs01/Dshare/購買\guest/開示データ/納期関係/納期管理開示.xls'
                    ,header=1, usecols=use_cols,)
                df_kaiji=df_kaiji.fillna('')

                #品目コードから購買発注番号を所得-------------------------------------------
                # 「購買発注番号」の次に「品目コード2（空）」を追加
                col_index = df_manabu.columns.get_loc("購買発注番号")
                df_manabu.insert(col_index + 1, "購買発注番号2", "")

                # ① df_kaiji から $数値$ 抜き出し
                df_kaiji["番号抽出"] = df_kaiji["メーカー名_型式"].str.extract(r"\$(\d+)\$")

                # ② 各行をループして条件を確認しながら処理
                for idx, row in df_manabu.iterrows():
                    品目コード = str(row["品目コード"])

                    # 条件1: 品目コードが62で始まり、7文字目が1または3
                    if (
                        len(品目コード) >= 7 and
                        品目コード[0] == "6" and
                        品目コード[1] == "2" and
                        品目コード[6] in ["1", "3"]
                    ):
                        # 購買発注番号の先頭0を除去
                        発注番号 = str(row["購買発注番号"]).lstrip("0")

                        # df_kaijiの$番号$と一致する行を探す
                        matched = df_kaiji[df_kaiji["番号抽出"] == 発注番号]

                        if not matched.empty:
                            注文番号 = matched.iloc[0]["注文番号"]
                            注文番号_前半 = 注文番号.split("-")[0]
                            df_manabu.at[idx, "購買発注番号2"] = 注文番号_前半
                
                #スマートマットデータとまなぶくんデータをヒモ付ける（横に連結）-----------------------------
                # df_manabu に productCode列を追加（名前合わせ）
                df_manabu = df_manabu.rename(columns={"品目コード": "productCode"})
                # result に df_manabu を横方向で結合
                merged = result.merge(df_manabu, on="productCode", how="left")
                merged=merged.fillna('-')

                res_list=[]
                for i in merged.values:
                    res_list.append({                    
                        'productCode':i[0],
                        'productTitle':i[1],
                        'RemainingNumber':i[2],
                        'triggerRemainingNumber':i[3],
                        'tags':i[4],
                        'inventoryUnitPrice':i[5],
                        'inventoryPrice':i[6],
                        'location':i[7],
                        #まなぶくんデータ
                        '登録状態':i[8],
                        '発注状態':i[9],
                        '購買登録日':i[10],
                        '購買発注番号':i[11],
                        '購買発注番号2':i[12],                   
                        '依頼数量':i[13],
                        '数量単位':i[14],
                        '希望納期':i[15],
                        '納期回答':i[16],
                        '確定取引先':i[17],
                        '社内連絡事項':i[18],
                    })  

                return jsonify(res_list)
            else:
                return
            
        elif name=='まなぶくんデータと結合2': 
            if 'file' not in request.files:
                return jsonify({'error': 'ファイルがありません'}), 400

            file = request.files['file']
            content = file.read().decode('cp932')  # ファイル内容を読み込み（例: cp932）

            list_data = request.form['list_data']
            list_data=json.loads(list_data)
            #所得したlist_dataの行数を所得
            rows = len(list_data)
            cols = len(list_data[0]) if rows > 0 else 0 # 列数（キー数）
            # print(cols)
            if cols==8 : #行数が８の時のみ実行                
                #スマートマットデータ
                result = pd.DataFrame(list_data ,
                columns=["productCode", "productTitle","RemainingNumber", "triggerRemainingNumber","tags", "inventoryUnitPrice","inventoryPrice", "location" ]
                    )
                # print(result)
                #まなぶくんデータの所得-----------------------------------
                use_cols = [1, 2, 3, 7,9, 13, 14, 16, 17,52,58]
                df_manabu = pd.read_csv(
                    StringIO(content), #取り込んだデータをパンダスで開く
                    encoding="cp932",
                    sep="\t",
                    usecols=use_cols,
                    dtype={7: str},       # ← インデックス指定で文字型に
                    on_bad_lines='skip'   # ← 不正行スキップ（必要なら）
                )
                df_manabu=df_manabu.fillna('')
                df_manabu = df_manabu[df_manabu['発注状態'] != '完納'] #発注状態から完納を除く 
                #納期管理開示.xlsをパンダスで開く------------------------------------------
                use_cols = [0, 7]
                df_kaiji = pd.read_excel('//jogfs01/Dshare/購買\guest/開示データ/納期関係/納期管理開示.xls'
                    ,header=1, usecols=use_cols,)
                df_kaiji=df_kaiji.fillna('')

                #品目コードから購買発注番号を所得-------------------------------------------
                # 「購買発注番号」の次に「品目コード2（空）」を追加
                col_index = df_manabu.columns.get_loc("購買発注番号")
                df_manabu.insert(col_index + 1, "購買発注番号2", "")

                # ① df_kaiji から $数値$ 抜き出し
                df_kaiji["番号抽出"] = df_kaiji["メーカー名_型式"].str.extract(r"\$(\d+)\$")

                # ② 各行をループして条件を確認しながら処理
                for idx, row in df_manabu.iterrows():
                    品目コード = str(row["品目コード"])

                    # 条件1: 品目コードが62で始まり、7文字目が1または3
                    if (
                        len(品目コード) >= 7 and
                        品目コード[0] == "6" and
                        品目コード[1] == "2" and
                        品目コード[6] in ["1", "3"]
                    ):
                        # 購買発注番号の先頭0を除去
                        発注番号 = str(row["購買発注番号"]).lstrip("0")

                        # df_kaijiの$番号$と一致する行を探す
                        matched = df_kaiji[df_kaiji["番号抽出"] == 発注番号]

                        if not matched.empty:
                            注文番号 = matched.iloc[0]["注文番号"]
                            注文番号_前半 = 注文番号.split("-")[0]
                            df_manabu.at[idx, "購買発注番号2"] = 注文番号_前半
                
                #スマートマットデータとまなぶくんデータをヒモ付ける（横に連結）-----------------------------
                 # #品目コードでグループ化 & 合計を所得-------------------------
                manabu_sum=(
                    df_manabu.groupby(
                        ["品目コード", "数量単位"],
                        as_index=False
                    )
                    .agg({
                        "依頼数量": "sum"
                    })
                )
                # df_manabu に productCode列を追加（名前合わせ）
                manabu_sum = manabu_sum.rename(columns={"品目コード": "productCode"})
                # result に df_manabu を横方向で結合
                merged = result.merge(manabu_sum, on="productCode", how="left")
                merged=merged.fillna('-')

                res_list=[]
                for i in merged.values:
                    res_list.append({                    
                        'productCode':i[0],
                        'productTitle':i[1],
                        'RemainingNumber':i[2],
                        'triggerRemainingNumber':i[3],
                        'tags':i[4],
                        'inventoryUnitPrice':i[5],
                        'inventoryPrice':i[6],
                        'location':i[7],
                        #まなぶくんデータ   
                        '数量単位':i[8],                             
                        '依頼数量':i[9],
                                              
                    })  

                #まなぶくんデータも作成
                res_list2=[]
                for i in df_manabu.values:
                    res_list2.append({
                        '登録状態':i[0],
                        '発注状態':i[1],
                        '購買登録日':i[2],
                        '購買発注番号':i[3],
                        '購買発注番号2':i[4], 
                        '品目コード':i[5],                       
                        '依頼数量':i[6],
                        '数量単位':i[7],
                        '希望納期':i[8],
                        '納期回答':i[9],
                        '確定取引先':i[10],
                        '社内連絡事項':i[11],
                    })

                # print(df_manabu)

                return jsonify(res_list,res_list2)
            else:
                return
        
        elif name=='CVD_upload': 
            list_data = request.form['list_data']
            list_data=json.loads(list_data)

            df = pd.DataFrame(list_data ,
            columns=["登録状態", "発注状態","購買登録日", "購買発注番号","購買発注番号2", "品目コード","依頼数量", "数量単位","希望納期", "納期回答","確定取引先", "社内連絡事項"]
                )
            # print(df)


            #CSVファイルで保存する
            df.to_csv(apt_path+"購買依頼_発注検索.csv", header=True, index=False,encoding='cp932') 

            # ダウンロード設定================
            response = make_response()
             # ★ポイント2：UTF-8で読み込み（バイナリでなくテキストでOK）
            with open(apt_path + "購買依頼_発注検索.csv", "rb") as f:response.data = f.read()

            # ★ポイント3
            # ファイル名（日本語対応）
            from urllib.parse import quote
            downloadFileName = '購買依頼_発注検索.csv'
            quoted_filename = quote(downloadFileName)
            response.headers['Content-Disposition'] = f"attachment; filename*=UTF-8''{quoted_filename}"

            # ★ポイント4
            response.mimetype = "text/csv"
            return response
        
       
        elif name == 'ロケーションメール追加':
            data = request.json
            location = data.get('location')
            address = data.get('address')
            send_flag=data.get('send_flag')           
            if not location or not address :
                return jsonify({'error':'locationとaddressは必須です'}),400

            con = psycopg2.connect('dbname=app_01 host=localhost user=tankei001 password=tankei001')
            cur = con.cursor()
            cur.execute(''' INSERT INTO b066_smart_mat_address (location, address, send_flag) 
                        VALUES ('{0}', '{1}', '{2}') '''.format (location, address, send_flag))
            con.commit()
            con.close()
            return jsonify({'status':'success'})
        
        elif name == 'ロケーションメール編集':
            data = request.json
            old_location = data.get('old_location')
            old_address = data.get('old_address')           
            new_send_flag=data.get('new_send_flag')
            if not old_location or not old_address or new_send_flag is None:
                return jsonify({'error':'必要なデータが不足しています'}),400

            con = psycopg2.connect('dbname=app_01 host=localhost user=tankei001 password=tankei001')
            cur = con.cursor()
            cur.execute("""
                UPDATE b066_smart_mat_address 
                SET send_flag={0} 
                WHERE location='{1}' AND address='{2}'
            """ .format(new_send_flag, old_location, old_address ))
            con.commit()
            con.close()
            return jsonify({'status':'success'})
        
        elif name == 'ロケーションメール削除':
            data = request.json
            old_location = data.get('old_location')
            old_address = data.get('old_address') 
            # print(old_location)
            # print(old_address)
            # print(new_send_flag)
            if not old_location or not old_address :
                return jsonify({'error':'必要なデータが不足しています'}),400

            con = psycopg2.connect('dbname=app_01 host=localhost user=tankei001 password=tankei001')
            cur = con.cursor()
            cur.execute("""
                DELETE FROM b066_smart_mat_address 
                WHERE location='{0}' AND address='{1}'
            """ .format(old_location, old_address ))
            con.commit()
            con.close()
            return jsonify({'status':'success'})
        
        
        
        

        

    



api.add_resource(smart_mat_url, '/api/smart_mat_url/<name>')


if __name__ == "__main__":
   app.run(host='localhost', debug=True,port=5001)
    # app.run(debug=True, host='0.0.0.0', port=5001)