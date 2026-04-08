def obtener_historial():
    conn = get_db_connection()
    cursor = conn.cursor()
    # Consulta SQL con JOIN para traer nombres reales
    sql = """
        SELECT Person.name, Person.lastname, Dog.name, Adoption.adoption_date
        FROM Adoption
        INNER JOIN Adopter ON Adoption.adopter_id = Adopter.person_id
        INNER JOIN Person ON Adopter.person_id = Person.id
        INNER JOIN Dog ON Adoption.dog_id = Dog.id
    """
    cursor.execute(sql)
    resultado = cursor.fetchall() # Esto trae la lista de nombres
    conn.close()
    return resultado