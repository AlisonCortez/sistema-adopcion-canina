import config

def get_available_dogs():
    conn = config.get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, age, breed FROM Dog WHERE adopted = FALSE")
    res = cur.fetchall()
    cur.close()
    conn.close()
    return res

def get_dog_by_id(dog_id):
    conn = config.get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, age, breed FROM Dog WHERE id = %s", (dog_id,))
    res = cur.fetchone()
    cur.close()
    conn.close()
    return res

def register_adoption_transactional(dog_id, adopter_name, adopter_lastname, address, id_card):
    conn = config.get_db_connection()
    cur = conn.cursor()
    try:
        conn.autocommit = False
        cur.execute("INSERT INTO Person (name, lastName, id_card) VALUES (%s, %s, %s)", (adopter_name, adopter_lastname, id_card))
        p_id = cur.lastrowid
        cur.execute("INSERT INTO Adopter (person_id, address) VALUES (%s, %s)", (p_id, address))
        cur.execute("UPDATE Dog SET adopted = TRUE WHERE id = %s", (dog_id,))
        cur.execute("INSERT INTO Adoption (adopter_id, dog_id, adoption_date) VALUES (%s, %s, CURDATE())", (p_id, dog_id))
        conn.commit()
        return True
    except Exception as e:
        print(f"Error: {e}")
        conn.rollback()
        return False
    finally:
        cur.close()
        conn.close()

def get_adoption_history():
    conn = config.get_db_connection()
    cur = conn.cursor()
    try:
        # Consulta exacta para tus tablas Person.id y Dog.id
        query = """
            SELECT d.name, p.name, p.lastName, a.adoption_date 
            FROM Adoption a
            INNER JOIN Dog d ON a.dog_id = d.id
            INNER JOIN Person p ON a.adopter_id = p.id
            ORDER BY a.adoption_date DESC
        """
        cur.execute(query)
        return cur.fetchall()
    except:
        return []
    finally:
        cur.close()
        conn.close()
