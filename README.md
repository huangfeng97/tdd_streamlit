# 收料通知单作数工具

## 安装

pip install flask pandas openpyxl

## 启动

streamlit run app.py
或
python -m streamlit run app.py      ->目前使用该命令

## 浏览器访问

http://localhost:8501

## 部署到服务器

1. 安装 Python 3.10+
2. pip install -r requirements.txt
3. streamlit run app.py --server.port 8501 --server.address 0.0.0.0

## Nginx反向代理（可选）

将域名转发到8501端口即可。
