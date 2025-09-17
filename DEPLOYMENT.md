# Deployment Instructions for CampusCare

## Frontend Deployment (Netlify)

1. Install required packages:
   ```bash
   npm install netlify-cli -g
   ```

2. Build the static files:
   ```bash
   python manage.py collectstatic --noinput
   ```

3. Push your code to GitHub

4. On Netlify:
   - Connect to your GitHub repository
   - Set build settings:
     - Build command: `python manage.py collectstatic --noinput`
     - Publish directory: `build/frontend`
   - Set environment variables:
     - DJANGO_SETTINGS_MODULE=campuscare.settings

## Backend Deployment (Heroku or similar)

1. Install Heroku CLI if deploying to Heroku:
   ```bash
   npm install -g heroku
   ```

2. Create a new app on your chosen platform

3. Set up environment variables:
   ```bash
   DJANGO_SECRET_KEY=your_secret_key
   DJANGO_DEBUG=False
   DATABASE_URL=your_database_url
   DJANGO_SECURE_SSL_REDIRECT=True
   ```

4. Deploy the backend:
   ```bash
   git push heroku main
   ```

5. Run database migrations:
   ```bash
   heroku run python manage.py migrate
   ```

## Important Notes

1. Make sure all static files are collected:
   ```bash
   python manage.py collectstatic --noinput
   ```

2. Update the CORS settings to allow requests from your Netlify domain

3. Update the database settings in production:
   - Use environment variables for sensitive information
   - Set up a production database (PostgreSQL recommended)

4. Security checklist:
   - Set DEBUG=False in production
   - Use secure HTTPS connections
   - Set proper ALLOWED_HOSTS
   - Use strong SECRET_KEY
   - Enable security middleware

5. Monitor your application:
   - Set up error tracking
   - Configure logging
   - Monitor performance

## Local Development

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment variables:
   ```bash
   DJANGO_SECRET_KEY=your_development_key
   DJANGO_DEBUG=True
   ```

3. Run migrations:
   ```bash
   python manage.py migrate
   ```

4. Start development server:
   ```bash
   python manage.py runserver
   ```