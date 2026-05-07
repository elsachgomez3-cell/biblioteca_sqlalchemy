from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# ---------------------------------------------------
# CONFIGURACIÓN
# ---------------------------------------------------

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///biblioteca.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ---------------------------------------------------
# TABLA INTERMEDIA (N-M)
# ---------------------------------------------------

libro_genero = db.Table(
    'libro_genero',

    db.Column(
        'libro_id',
        db.Integer,
        db.ForeignKey('libro.id'),
        primary_key=True
    ),

    db.Column(
        'genero_id',
        db.Integer,
        db.ForeignKey('genero.id'),
        primary_key=True
    )
)

# ---------------------------------------------------
# MODELO AUTOR
# ---------------------------------------------------

class Autor(db.Model):

    __tablename__ = 'autor'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nombre = db.Column(
        db.String(100),
        nullable=False
    )

    nacionalidad = db.Column(
        db.String(100),
        nullable=False
    )

    # RELACIÓN 1-N
    libros = db.relationship(
        'Libro',
        backref='autor',
        cascade='all, delete',
        lazy=True
    )

    def __repr__(self):
        return f'<Autor {self.nombre}>'

# ---------------------------------------------------
# MODELO LIBRO
# ---------------------------------------------------

class Libro(db.Model):

    __tablename__ = 'libro'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    titulo = db.Column(
        db.String(150),
        nullable=False
    )

    anio = db.Column(
        db.Integer,
        nullable=False
    )

    autor_id = db.Column(
        db.Integer,
        db.ForeignKey('autor.id'),
        nullable=False
    )

    # RELACIÓN N-M
    generos = db.relationship(
        'Genero',
        secondary=libro_genero,
        backref='libros'
    )

    def __repr__(self):
        return f'<Libro {self.titulo}>'

# ---------------------------------------------------
# MODELO GENERO
# ---------------------------------------------------

class Genero(db.Model):

    __tablename__ = 'genero'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nombre = db.Column(
        db.String(100),
        nullable=False
    )

    def __repr__(self):
        return f'<Genero {self.nombre}>'

# ---------------------------------------------------
# FUNCIÓN: CREAR BASE DE DATOS
# ---------------------------------------------------

def init_db():

    with app.app_context():

        db.create_all()

        print("\n✅ BASE DE DATOS CREADA")

# ---------------------------------------------------
# FUNCIÓN: INSERTAR DATOS
# ---------------------------------------------------

def insert_data():

    with app.app_context():

        # AUTORES
        autor1 = Autor(
            nombre="Gabriel Garcia Marquez",
            nacionalidad="Colombiano"
        )

        autor2 = Autor(
            nombre="Isaac Newton",
            nacionalidad="Ingles"
        )

        autor3 = Autor(
            nombre="J.K Rowling",
            nacionalidad="Britanica"
        )

        db.session.add_all([
            autor1,
            autor2,
            autor3
        ])

        # GENEROS
        genero1 = Genero(nombre="Ficcion")
        genero2 = Genero(nombre="Ciencia")
        genero3 = Genero(nombre="Historia")
        genero4 = Genero(nombre="Tecnologia")

        db.session.add_all([
            genero1,
            genero2,
            genero3,
            genero4
        ])

        # LIBROS
        libro1 = Libro(
            titulo="Cien años de soledad",
            anio=1967,
            autor=autor1
        )

        libro2 = Libro(
            titulo="El amor en los tiempos del colera",
            anio=1985,
            autor=autor1
        )
        libro3 = Libro(
            titulo="Principia Mathematica",
            anio=1687,
            autor=autor2
        )

        libro4 = Libro(
            titulo="Harry Potter y la Piedra Filosofal",
            anio=1997,
            autor=autor3
        )

        libro5 = Libro(
            titulo="Harry Potter y la Camara Secreta",
            anio=1998,
            autor=autor3
        )

        # RELACIONES N-M
        libro1.generos.append(genero1)

        libro2.generos.append(genero1)

        libro3.generos.extend([
            genero2,
            genero3
        ])

        libro4.generos.extend([
            genero1,
            genero4
        ])

        libro5.generos.append(genero1)

        db.session.add_all([
            libro1,
            libro2,
            libro3,
            libro4,
            libro5
        ])

        db.session.commit()

        print("\n✅ DATOS INSERTADOS")

# ---------------------------------------------------
# FUNCIÓN: CONSULTAR DATOS
# ---------------------------------------------------

def query_data():

    with app.app_context():

        print("\n========== AUTORES Y LIBROS ==========")

        autores = Autor.query.all()

        for autor in autores:

            print(f"\n👤 Autor: {autor.nombre}")

            for libro in autor.libros:

                print(f"📘 Libro: {libro.titulo}")

        print("\n========== GENEROS Y LIBROS ==========")

        generos = Genero.query.all()

        for genero in generos:

            print(f"\n📚 Genero: {genero.nombre}")

            for libro in genero.libros:

                print(f"📖 Libro: {libro.titulo}")

# ---------------------------------------------------
# FUNCIÓN: ACTUALIZAR DATOS
# ---------------------------------------------------

def update_data():

    with app.app_context():

        libro = Libro.query.first()

        if libro:

            libro.titulo = "Nuevo Titulo Actualizado"

            db.session.commit()

            print("\n✅ LIBRO ACTUALIZADO")

# ---------------------------------------------------
# FUNCIÓN: ELIMINAR DATOS
# ---------------------------------------------------

def delete_data():

    with app.app_context():

        autor = Autor.query.first()

        if autor:

            db.session.delete(autor)

            db.session.commit()

            print("\n✅ AUTOR ELIMINADO EN CASCADA")

# ---------------------------------------------------
# EJECUCIÓN PRINCIPAL
# ---------------------------------------------------

if __name__ == '__main__':

    init_db()

    insert_data()

    query_data()

    update_data()

    delete_data()