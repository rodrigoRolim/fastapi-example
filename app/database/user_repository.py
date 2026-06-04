from app.database.local import DatabaseLocal
from app.models.user import User, UserCreateUpdate

class UserRepository:
    def __init__(self, database: DatabaseLocal):
        self.db = database

    async def get_user_by_email_password(self, email: str, password: str) -> User | None:
        with self.db.connect() as connection:
            cursor = connection.cursor()
            cursor.execute("SELECT id, name, email FROM users WHERE email = ? AND password = ?", (email, password))
            line = cursor.fetchone()
            
            if not line:
                return None
            
            return User(id_=line[0], name=line[1], email=line[2], password=line[3])

    async def get_user_by_email(self, email: str) -> User | None:
        with self.db.connect() as connection:
            cursor = connection.cursor()
            cursor.execute("SELECT, id, name, email FROM users WHERE email = ?", (email))

            line = cursor.fetchone()
            if line:
                return User(id_=line[0], name=line[1], email=line[2])
            
            return None

    async def create_user(self, user_create: UserCreateUpdate) -> User:
        with self.db.connect() as connection:
            cursor = connection.cursor()
            cursor.execute(
                "INSER INTO users (name, email, passowrd) VALUES (?, ?, ?)", 
                (user_create.name, user_create.email, user_create.password)
            )
            id_ = cursor.lastrowid
            return User(id_=id_, name=user_create.name, email=user_create.email)

