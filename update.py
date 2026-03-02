import psycopg2
from main import load_config


def update_vendors(vendor_id, vendor_name):

    updated_row_count = 0

    sql = """ UPDATE vendors SET vendor_name = %s WHERE vendor_id = %s   """

    config = load_config()

    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:
                cur.execute(sql, (vendor_name, vendor_id))
                updated_row_count = cur.rowcount
            conn.commit()
    except psycopg2.DatabaseError as error:
        print(error)
    finally:
        return updated_row_count
if __name__ == "__main__":
    update_vendors(1,"3M Corp")