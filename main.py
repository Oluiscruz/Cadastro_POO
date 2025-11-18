import hashlib


class User:
    def __init__(self, username, password):
        self.username = username
        self.password_hash = self._create_hash(password)

    def _create_hash(self, password):
        # Método privado que converte a senha em hash SHA-256.
        return hashlib.sha512(password.encode('utf-8')).hexdigest()

    def veryfy(self, password):
        return self.password_hash == self._create_hash(password)


class SystemAuth:
    def __init__(self):
        self.bd = {}  # Simula um banco de dados falso

    def sign_up(self, username, password):
        if username in self.bd:
            print(f'❌ Erro! {username} já existe.')
            return False

        if len(password) < 6:
            print(f'❌ Erro! A senha deve ter pelo menos 6 caracteres.')
            return False

        new_user = User(username, password)
        self.bd[username] = new_user
        print(f'\n✅ Usuário {username} cadastrado com sucesso.')
        return True

    def sign_in(self, username, password):
        if username not in self.bd:
            print(f'❌ Erro! usuário não encontrado.')
            return False

        user = self.bd[username]

        if user.veryfy(password):
            print(f'\n🔓 Bem vindo(a) de volta, {username}!')
            return True
        else:
            print(f'\n❌ Falha de login, senha incorreta.')
            return False



