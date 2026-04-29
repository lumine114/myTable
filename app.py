from flask import Flask, render_template, request, jsonify, redirect, url_for
import json
import os

app = Flask(__name__)

# 数据文件路径
DATA_FILE = 'grid_data.json'

def load_grid_data():
    """加载网格数据"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    # 默认数据
    return {
        'title': '网格标签系统',
        'rows': 8,
        'cols': 8,
        'cells': []
    }

def save_grid_data(data):
    """保存网格数据"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    """首页 - 显示网格"""
    grid_data = load_grid_data()
    return render_template('index.html', grid_data=grid_data)

@app.route('/cell/<int:row>/<int:col>')
def cell_detail(row, col):
    """详情页 - 显示单个方格的详细内容"""
    grid_data = load_grid_data()
    
    # 查找对应的单元格
    cell_content = ''
    cell_title = f'方格 [{row}][{col}]'
    cell_color = '#ffffff'
    
    for cell in grid_data.get('cells', []):
        if cell['row'] == row and cell['col'] == col:
            cell_title = cell.get('title', cell_title)
            cell_content = cell.get('content', '')
            cell_color = cell.get('color', '#ffffff')
            break
    
    return render_template('detail.html', 
                          row=row, 
                          col=col,
                          title=cell_title,
                          content=cell_content,
                          color=cell_color,
                          grid_title=grid_data.get('title', '网格标签系统'))

@app.route('/api/grid', methods=['GET'])
def get_grid():
    """API - 获取网格数据"""
    return jsonify(load_grid_data())

@app.route('/api/grid', methods=['POST'])
def update_grid():
    """API - 更新网格数据"""
    data = request.json
    save_grid_data(data)
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True)
