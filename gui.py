from flask import Flask, render_template, request, jsonify
from cross_nets import calculate_cross_nets
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        data = request.json
        
        # Validate inputs
        sheet_length = float(data.get('sheet_length', 0))
        sheet_width = float(data.get('sheet_width', 0))
        box_length = float(data.get('box_length', 0))
        box_width = float(data.get('box_width', 0))
        box_height = float(data.get('box_height', 0))
        
        if sheet_length <= 0 or sheet_width <= 0:
            return jsonify({'error': 'Sheet dimensions must be positive'}), 400
        
        if box_length <= 0 or box_width <= 0 or box_height <= 0:
            return jsonify({'error': 'Box dimensions must be positive'}), 400
        
        # Calculate cross-shaped net dimensions
        net_length = box_length + 2 * box_height
        net_width = box_width + 2 * box_height
        
        # Calculate total nets
        total_nets = calculate_cross_nets(sheet_length, sheet_width, box_length, box_width, box_height)
        
        nets_along_length = int(sheet_length // net_length)
        nets_along_width = int(sheet_width // net_width)
        
        return jsonify({
            'total_nets': total_nets,
            'net_length': net_length,
            'net_width': net_width,
            'nets_along_length': nets_along_length,
            'nets_along_width': nets_along_width,
            'sheet_length': sheet_length,
            'sheet_width': sheet_width,
            'box_length': box_length,
            'box_width': box_width,
            'box_height': box_height
        })
    
    except ValueError:
        return jsonify({'error': 'Please enter valid numbers for all fields'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
