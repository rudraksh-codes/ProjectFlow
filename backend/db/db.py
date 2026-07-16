import os 
import psycopg2
from psycopg2 import DatabaseError
from psycopg2.extras import RealDictCursor


#environment variables 
DB_HOST = os.environ.get("DB_HOST")
DB_PORT = os.environ.get("DB_PORT")
DB_NAME = os.environ.get("DB_NAME")
DB_USER = os.environ.get("DB_USER")
DB_PASSWORD = os.environ.get("DB_PASSWORD")





#validate configuration 
required_variables = {
    "DB_HOST": DB_HOST,
    "DB_PORT": DB_PORT,
    "DB_NAME": DB_NAME,
    "DB_USER": DB_USER,
    "DB_PASSWORD": DB_PASSWORD,
}

missing = [
    variable 
    for variable, value in required_variables.items()
    if not value
]

if missing:
    raise EnvironmentError(
        f"Missing environment variables: {', '.join(missing)}"
    )







#connection
def get_connection():
    """
    Create and return a PostgreSQL connection.

    Returns 
    -------
    psycopg2.connection
    """
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        password=DB_PASSWORD,
        user=DB_USER,
        dbname=DB_NAME
    )



#get-task request for a client 
def get_task_requests_by_client(client_id):
    """
    Retrieve all task requests belonging to a client.

    Parameters
    ----------
    client_id : int

    Returns
    -------
    list[dict]
    """

    sql = """
    SELECT

        tr.id,
        c.company_name,
        t.title AS task_name,
        tr.request_date,
        tr.due_date,
        tr.fulfillment_date,
        tr.status

    FROM task_requests tr

    JOIN clients c
        ON tr.client_id = c.id

    JOIN tasks t
        ON tr.task_id = t.id

    WHERE tr.client_id = %s

    ORDER BY tr.request_date DESC;
    """

    connection = None

    try:
        connection = get_connection()

        with connection.cursor(
            cursor_factory = RealDictCursor
        ) as cursor: 
            
            cursor.execute(sql, (client_id,))

            return cursor.fetchall()
        
    except DatabaseError as error : 
        print("Database Error:", error) 

        return [] 
    
    finally:
        if connection is not None: 
            connection.close() 


print(get_task_requests_by_client(20))


#insert-task request 
def create_task_request(
        client_id,
        task_id,
        due_date
) -> int:
    """
    Insert a new task request.

    Returns
    -------
    int 
        Newly created request id
    """

    sql = """
    INSERT INTO task_requests
    (
        client_id,
        task_id,
        request_date,
        due_date,
        status
    )
    VALUES
    (
        %s,
        %s,
        CURRENT_DATE,
        %s,
        'Pending'
    )

    RETURNING id; 
    """

    connection = None 

    try :
        connection = get_connection() 
        
        with connection.cursor() as cursor: 
            cursor.execute(sql,(client_id,task_id,due_date))

            request_id = cursor.fetchone()[0] 

            connection.commit() 

            return request_id
        
    except DatabaseError as error:

        if connection:
            connection.rollback() 

        print(error) 

        return None
    
    finally:
        if connection:
            connection.close()

print(create_task_request(1, 1, "2026-07-10"))


# Get Single Task
# ============================================================

def get_task(task_id):
    """
    Return one task.
    """

    sql = """
    SELECT
        id,
        title,
        description,
        metadata
    FROM tasks
    WHERE id = %s;
    """

    connection = None

    try:

        connection = get_connection()

        with connection.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            cursor.execute(sql, (task_id,))

            return cursor.fetchone()

    except DatabaseError as error:

        print(error)

        return None

    finally:

        if connection:
            connection.close()



#update request status 
def update_request_status(
        request_id,
        new_status,
): 
    """
    Update request status.
    """

    sql = """
    UPDATE task_requests
    SET status = %s
    WHERE id = %s; 
    """
    connection = None

    try : 
        connection = get_connection() 
        with connection.cursor() as cursor :
            cursor.execute(sql,(new_status,request_id))

            connection.commit()

    except DatabaseError as error:

        if connection:
            connection.rollback() 

        print(error)

    finally:
        if connection:
            connection.close() 


print(update_request_status(1, "In Progress"))



#delete request 
def delete_request(request_id):
    """
    Delete one request.
    """

    sql = """
    DELETE FROM task_requests
    WHERE id = %s 
    RETURNING *;
    """

    connection = None 

    try : 
        connection = get_connection()

        with connection.cursor() as cursor:
            cursor.execute(sql, (request_id,))

            deleted = cursor.fetchone()
            connection.commit() 

        return deleted
    
    except DatabaseError as error:

        if connection:
            connection.rollback() 
        
        print(error) 

        return None
    
    finally:
        if connection:
            connection.close()

print(delete_request(24))



#  Example Usage
# ============================================================

if __name__ == "__main__":

    print("=" * 60)
    print("Task Requests for Client 1")
    print("=" * 60)

    requests = get_task_requests_by_client(1)

    for request in requests:
        print(request)

    print()

    print("=" * 60)
    print("Task 3")
    print("=" * 60)

    print(get_task(3))



