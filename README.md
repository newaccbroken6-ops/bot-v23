# Free Fire Bot - Linux

A Python-based Free Fire game bot.

## Deployment Options

### Deploy to Render (Background Worker)

1. Sign up at [Render](https://render.com/) if you haven't already
2. Fork this repository to your GitHub account
3. Go to your Render dashboard
4. Click "New+" and select "Background Worker"
5. Connect your GitHub account and select your forked repository
6. Configure the service:
   - Name: `linux-free-fire-bot`
   - Environment: `Python`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python Nm.py`
7. Click "Create Background Worker"

### Deploy to Heroku

1. Install the [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli)
2. Login to Heroku:
   ```bash
   heroku login
   ```
3. Create a new Heroku app:
   ```bash
   heroku create your-app-name
   ```
4. Set the stack to container (required for worker processes):
   ```bash
   heroku stack:set container
   ```
5. Deploy the app:
   ```bash
   git push heroku main
   ```
6. Scale the worker:
   ```bash
   heroku ps:scale worker=1
   ```

### Deploy to Vercel

1. Install Vercel CLI:
   ```bash
   npm install -g vercel
   ```

2. Login to your Vercel account:
   ```bash
   vercel login
   ```

3. Deploy the project:
   ```bash
   vercel
   ```

## Local Development

To run the bot locally:

```bash
python Nm.py
```

To run the web interface (for status checking):

```bash
python app.py
```

## Testing Pb2 Modules

To test if all protobuf modules are correctly imported:

```bash
python simple_test.py
```

## Project Structure

- `Nm.py` - Main bot implementation (the actual bot that connects to Free Fire)
- `Pb2/` - Protobuf generated Python files
- `api/` - Vercel serverless functions
- `app.py` - Web interface for status checking
- `requirements.txt` - Python dependencies
- `vercel.json` - Vercel configuration
- `render.yaml` - Render configuration (configured as Background Worker)
- `Procfile` - Heroku process configuration
- `runtime.txt` - Python runtime version

## Requirements

- Python 3.9+
- Dependencies listed in `requirements.txt`

## Important Notes

The main bot logic is in `Nm.py` which runs as a continuous process. This is why we're using Render's Background Worker service or Heroku's worker processes rather than a web service, as the bot needs to maintain persistent connections to the game servers.