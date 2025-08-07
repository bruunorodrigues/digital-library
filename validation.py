from supabaseClient import supabase

def validate(id_user, id_book, id_employee):
    response_user = supabase.table('users').select('id').eq('id', id_user).execute()
    if not response_user.data:
        print(f'User not found! Response: {response_user}')
        return {'status': 0, 'message': 'User not found!'}

    response_book = supabase.table('books').select('id').eq('id', id_book).execute()
    if not response_book.data:
        print(f'Book not found! Response: {response_book}')
        return {'status': 0, 'message': 'Book not found!'}

    response_employee = supabase.table('employees').select('id').eq('id', id_employee).execute()
    if not response_employee.data:
        print(f'Employee not found! Response: {response_employee}')
        return {'status': 0, 'message': 'Employee not found!'}

    return {'status': 1, 'message': 'Successfully validated'}

def bookAvailable(id_book):
    isAvailable = supabase.table('books').select('*').eq('id', id_book).eq('available', True).execute()
    if not isAvailable.data or len(isAvailable.data) == 0:
        return {'status': 0, 'message': 'Book is not available! '}
    return {'status': 1, 'message': 'Book is available! '}