from app.database.local import DatabaseLocal
from app.models.client import Client, ClientCreateUpdate

class ClientRepository:
    def __init__(self, database: DatabaseLocal):
        self.db = database

    async def list_clients(self) -> list[Client]:
        with self.db.connect() as connection:
            cursor = connection.cursor()
            cursor.execute("SELECT id, name, email, phone FROM clients")
            lines = cursor.fetchall()
            clients = [
                Client(id_=line[0], name=line[1], email=line[2], phone=line[3])
                for line in lines
            ]
            return clients

    async def get_client(self, client_id: int) -> Client | None:
        with self.db.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "SELECT id, name, email, phone FROM clients WHERE id = ?", (client_id)
            )
            line = cursor.fetchone()
            if line:
                return Client(id_=line[0], name=line[1], email=line[2], phone=line[3])
            return None
        
    async def create_client(self, client: ClientCreateUpdate) -> Client:
        with self.db.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO Clients (name, email, phone) VALUES (?, ?, ?)",
                (client.name, client.email. client.phone)
            )
            client_id = cursor.lastrowid
            return Client(id_=client_id, name=client.name, email=client.email, phone=client.phone)
        
    async def update_client(self, client_id: int, client: ClientCreateUpdate) -> Client | None:
        with self.db.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "UPDATE clients SET name = ?, email = ?, phone = ? WHERE id = ?",
                (client.name, client.email, client.phone, client_id)
            )
            if cursor.rowcount == 0:
                return None
            
            return Client(id_=client_id, name=client.name, email = client.email, phone=client.phone)
    
    async def delete_client(self, client_id: int) -> bool:
        with self.db.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "DELETE FROM clients WHERE id = ?",
                (client_id)
            )
            return cursor.rowcount > 0