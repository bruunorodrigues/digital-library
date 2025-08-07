# app.py
from flask import Flask, request, jsonify
from supabaseClient import supabase, port
from ping import ping_bp
from validation import validate, bookAvailable

app = Flask(__name__)

# Rota de teste (ping)
@app.route('/ping')
def ping():
    return jsonify({"message": "Server running with Flask!"})

# Rota principal
@app.route('/')
def home():
    return 'Flask server running!'

# Rota para adicionar livros
@app.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()
    response = supabase.table('books').insert({
        "name": data['name'],
        "author": data['author'],
        "publisher": data['publisher'],
        "released_date": data['released_date'],
        "isbn": data['isbn'],
        "literary_genre": data['literary_genre'],
        "age_rating": data['age_rating'],
        "available": True
    }).execute()
    return jsonify({
        'status': 1,
        'message': 'Book inserted successfully.',
        'data': response.data
    }), 201

@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    response = supabase.table('books').delete().eq('id', book_id).execute()
    return jsonify({
        'status': 1,
        'message': 'Book deleted successfully.',
        'data': response.data
    })

@app.route('/users', methods=['POST'])
def add_user():
    data = request.get_json()
    response = supabase.table('users').insert({
        "name": data['name'],
        "email": data['email'],
        "phone_number": data['phone_number'],
    }).execute()
    return jsonify({
        'status': 1,
        'message': 'User inserted successfully.',
        'data': response.data
    }), 201

@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    response = supabase.table('users').delete().eq('id', user_id).execute()
    return jsonify({
        'status': 1,
        'message': 'User deleted successfully.',
        'data': response.data
    })

@app.route('/employees', methods=['POST'])
def add_employe():
    data = request.get_json()
    response = supabase.table('employees').insert({
        "name": data['name'],
        "registration_number": data ['registration_number'],
    }).execute()
    return jsonify({
        'status': 1,
        'message': 'Employee inserted successfully',
        'data': response.data
    }), 201

@app.route('/employees/<int:employee_id>', methods=['DELETE'])
def delete_employee(employee_id):
    response = supabase.table('employees').delete().eq('id', employee_id).execute()
    return jsonify({
        'status': 1,
        'message': 'Employee deleted successfully.',
        'data': response.data
    })

@app.route('/consult_rented_books', methods=['GET'])
def check_rented_books():
    response = supabase.table('rented_books').select('*').execute()
    return jsonify({
        'status': 1,
        'message': 'Successful query.',
        'data': response.data
    }),201

@app.route('/rented_books', methods=['POST'])
def rented_books():
    data = request.get_json()

    validation_result = validate(data['id_user'], data['id_book'], data['id_employee'])
    if validation_result['status'] == 0:
        return jsonify({ 'status': 0, 'message': validation_result['message'] }), 400

    available_result = bookAvailable(data['id_book'])
    if available_result['status'] == 0:
        return jsonify({ 'status': 0, 'message': available_result['message'] }), 400

    response = supabase.table('rented_books').insert({
        'id_user': data['id_user'],
        'id_book': data['id_book'],
        'id_employee': data['id_employee'],
        'rented_in': data['rented_in'],
        'returned_in': data['returned_in']
    }).execute()

    supabase.table('books').update({ 'available': False }).eq('id', data['id_book']).execute()

    return jsonify({
        'status': 1,
        'message': 'Rented books fetched successfully.',
        'data': response.data
    }),200

if __name__ == '__main__':
    app.run(debug=True, port=port)
