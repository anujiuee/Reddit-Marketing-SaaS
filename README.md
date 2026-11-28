# Reddit Marketing SaaS

Automated Reddit marketing and engagement platform that helps businesses discover relevant conversations and engage with potential customers intelligently.

## 🚀 Features

- **Keyword Extraction**: Extract keywords from websites, PRDs, or documents using AI
- **Reddit Search**: Global search across subreddits with intelligent filtering
- **Sentiment Analysis**: Analyze post sentiment to determine engagement strategy
- **AI Comment Generation**: Generate contextual comments based on post sentiment
- **Campaign Management**: Track and manage multiple marketing campaigns
- **Analytics Dashboard**: Monitor engagement metrics and campaign performance
- **Account Management**: Manage multiple Reddit accounts with health monitoring

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   React Frontend │    │  FastAPI Backend │    │   PostgreSQL DB │
│                 │◄───┤                 │◄───┤                 │
│   - Dashboard   │    │   - API Routes  │    │   - User Data   │
│   - Campaigns   │    │   - Services    │    │   - Campaigns   │
│   - Analytics   │    │   - Reddit Bot  │    │   - Posts       │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │              ┌─────────────────┐             │
         │              │   External APIs │             │
         └──────────────┤                 │─────────────┘
                        │   - Reddit API  │
                        │   - OpenAI API  │
                        └─────────────────┘
```

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **PostgreSQL** - Primary database
- **SQLAlchemy** - ORM
- **Pydantic** - Data validation
- **PRAW** - Reddit API wrapper
- **OpenAI** - AI comment generation
- **KeyBERT** - Keyword extraction

### Frontend
- **React** - UI framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **React Query** - API state management
- **React Router** - Navigation

### Infrastructure
- **Docker** - Containerization
- **Railway/Vercel** - Deployment
- **Supabase** - Database hosting

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL
- Docker (optional)

### Backend Setup

1. **Clone and navigate to backend**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
cp config.example.txt .env
# Edit .env with your API keys
```

5. **Run database migrations**
```bash
alembic upgrade head
```

6. **Start the server**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Setup

1. **Navigate to frontend**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Start development server**
```bash
npm start
```

### Docker Setup (Alternative)

```bash
docker-compose up --build
```

## 📁 Project Structure

```
reddit-marketing-saas/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application
│   │   ├── routers/             # API endpoints
│   │   └── __init__.py
│   ├── database/
│   │   ├── models.py            # SQLAlchemy models
│   │   └── database.py          # DB connection
│   ├── services/
│   │   ├── keyword_extractor.py # Keyword extraction
│   │   ├── reddit_service.py    # Reddit API integration
│   │   ├── ai_comment_generator.py
│   │   └── analytics_service.py
│   ├── utils/                   # Helper functions
│   ├── requirements.txt         # Python dependencies
│   └── config.example.txt       # Environment template
├── frontend/
│   ├── src/
│   │   ├── components/          # React components
│   │   ├── pages/              # Page components
│   │   ├── hooks/              # Custom hooks
│   │   ├── services/           # API calls
│   │   └── utils/              # Helper functions
│   ├── public/                 # Static assets
│   └── package.json            # Node dependencies
├── docker/                     # Docker configurations
├── docs/                       # Documentation
└── README.md
```

## 🔧 Configuration

### Required API Keys

1. **Reddit API**
   - Create app at: https://www.reddit.com/prefs/apps
   - Get `client_id` and `client_secret`

2. **OpenAI API**
   - Get API key from: https://platform.openai.com/api-keys

3. **Supabase/PostgreSQL**
   - Database URL and credentials

### Environment Variables

See `backend/config.example.txt` for all required environment variables.

## 🔄 API Workflow

1. **Campaign Creation**
   ```
   POST /api/campaigns
   {
     "name": "My Campaign",
     "target_url": "https://mywebsite.com",
     "keywords": ["startup", "SaaS", "productivity"]
   }
   ```

2. **Keyword Extraction**
   ```
   POST /api/keywords/extract
   {
     "url": "https://mywebsite.com",
     "method": "hybrid"
   }
   ```

3. **Reddit Search**
   ```
   POST /api/reddit/search
   {
     "keywords": ["startup", "SaaS"],
     "sort": "new",
     "limit": 50
   }
   ```

4. **AI Comment Generation**
   ```
   POST /api/comments/generate
   {
     "post_id": "abc123",
     "strategy": "promotional",
     "sentiment": "positive"
   }
   ```

## 📊 Features Roadmap

- ✅ Project setup and architecture
- ✅ Keyword extraction service
- ✅ Reddit search and sentiment analysis
- ⏳ AI comment generation
- ⏳ Campaign management dashboard
- ⏳ Analytics and reporting
- ⏳ Multi-account Reddit bot management
- ⏳ Advanced sentiment analysis
- ⏳ Automated posting with safety checks

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## ⚠️ Disclaimer

This tool is for educational and legitimate marketing purposes only. Users are responsible for complying with Reddit's Terms of Service and Community Guidelines. Always disclose promotional content and respect community rules.

## 🆘 Support

- Documentation: [Link to docs]
- Issues: [GitHub Issues]
- Community: [Discord/Slack link] 