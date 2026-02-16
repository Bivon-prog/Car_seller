# Car E-Commerce Platform 🚗

A full-stack car e-commerce platform built with Django, React, and Apache Cassandra (DataStax Astra DB).

## Features

- 🔍 Browse car inventory with filtering
- 🔐 User authentication (register/login)
- 🛒 Shopping cart functionality
- ❤️ Save favorite cars
- 👨‍💼 Admin panel for inventory management (CRUD operations)
- 📱 Responsive design with Tailwind CSS
- 🗄️ Scalable NoSQL database with Cassandra

## Tech Stack

### Backend
- **Framework**: Django 4.2 + Django REST Framework
- **Database**: Apache Cassandra (DataStax Astra DB)
- **Authentication**: JWT tokens (djangorestframework-simplejwt)
- **API**: RESTful API with CORS support

### Frontend
- **Framework**: React 18
- **Styling**: Tailwind CSS
- **Routing**: React Router v6
- **State Management**: Context API
- **HTTP Client**: Axios

## Architecture

### Database Design
Query-driven Cassandra data model with denormalized tables:
- `cars_by_id` - Primary lookup by VIN
- `cars_by_make` - Filter by manufacturer
- `cars_by_price_range` - Filter by price

See [CASSANDRA_SCHEMA.md](backend/CASSANDRA_SCHEMA.md) for detailed schema documentation.

## Getting Started

### Prerequisites
- Python 3.8+
- Node.js 14+
- DataStax Astra DB account (free tier available)

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
```

Edit `.env` and add your Astra DB credentials:
```
ASTRA_ENABLED=true
ASTRA_DB_TOKEN=your_token_here
ASTRA_DB_ID=your_database_id
ASTRA_DB_REGION=your_region
ASTRA_DB_KEYSPACE=default_keyspace
```

5. Create admin user:
```bash
python create_admin_user.py
```

6. Populate sample data (optional):
```bash
python populate_astra.py
```

7. Run the server:
```bash
python manage.py runserver
```

Backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Configure environment variables:
```bash
cp .env.example .env
```

4. Start the development server:
```bash
npm start
```

Frontend will be available at `http://localhost:3000`

## Default Admin Credentials

```
Email: admin@carshop.com
Password: admin123
```

## API Endpoints

### Cars
- `GET /api/cars/` - List all cars
- `POST /api/cars/` - Create new car
- `GET /api/cars/{vin}/` - Get car details
- `PUT /api/cars/{vin}/` - Update car
- `DELETE /api/cars/{vin}/` - Delete car

### Users
- `POST /api/users/register/` - Register new user
- `POST /api/users/login/` - Login user
- `GET /api/users/profile/` - Get user profile

## Project Structure

```
car-ecommerce/
├── backend/
│   ├── cars/              # Car app
│   ├── users/             # User app
│   ├── config/            # Django settings
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── context/       # Context providers
│   │   ├── services/      # API services
│   │   └── App.js
│   └── package.json
└── README.md
```

## Documentation

- [Cassandra Schema](backend/CASSANDRA_SCHEMA.md)
- [Integration Guide](INTEGRATION_GUIDE.md)
- [Astra DB Setup](ASTRA_DB_SETUP.md)
- [Features Added](FEATURES_ADDED.md)

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is open source and available under the MIT License.

## Acknowledgments

- DataStax Astra DB for cloud Cassandra hosting
- Django REST Framework for the robust API framework
- React and Tailwind CSS for the modern frontend
