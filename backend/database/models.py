from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, Float, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    campaigns = relationship("Campaign", back_populates="owner")
    reddit_accounts = relationship("RedditAccount", back_populates="user")

class Campaign(Base):
    __tablename__ = "campaigns"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    target_url = Column(String, nullable=False)  # Website to promote
    keywords = Column(JSON)  # Extracted keywords
    status = Column(String, default="active")  # active, paused, completed
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Foreign Keys
    user_id = Column(Integer, ForeignKey("users.id"))
    
    # Relationships
    owner = relationship("User", back_populates="campaigns")
    posts = relationship("RedditPost", back_populates="campaign")
    comments = relationship("AIComment", back_populates="campaign")

class RedditAccount(Base):
    __tablename__ = "reddit_accounts"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, nullable=False)
    client_id = Column(String, nullable=False)
    client_secret = Column(String, nullable=False)
    password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    karma = Column(Integer, default=0)
    account_age_days = Column(Integer, default=0)
    last_used = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Foreign Keys
    user_id = Column(Integer, ForeignKey("users.id"))
    
    # Relationships
    user = relationship("User", back_populates="reddit_accounts")
    comments = relationship("AIComment", back_populates="reddit_account")

class RedditPost(Base):
    __tablename__ = "reddit_posts"
    
    id = Column(Integer, primary_key=True, index=True)
    reddit_id = Column(String, unique=True, nullable=False)
    title = Column(String, nullable=False)
    content = Column(Text)
    url = Column(String)
    subreddit = Column(String, nullable=False)
    author = Column(String)
    score = Column(Integer, default=0)
    upvote_ratio = Column(Float)
    num_comments = Column(Integer, default=0)
    sentiment = Column(String)  # positive, negative, neutral
    relevance_score = Column(Float)  # How relevant to our keywords
    created_utc = Column(DateTime)
    discovered_at = Column(DateTime, default=datetime.utcnow)
    
    # Foreign Keys
    campaign_id = Column(Integer, ForeignKey("campaigns.id"))
    
    # Relationships
    campaign = relationship("Campaign", back_populates="posts")
    comments = relationship("AIComment", back_populates="post")

class AIComment(Base):
    __tablename__ = "ai_comments"
    
    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    strategy = Column(String)  # promotional, educational, counter_negative
    sentiment_target = Column(String)  # positive, negative, neutral
    posted = Column(Boolean, default=False)
    reddit_comment_id = Column(String)  # ID after posting to Reddit
    created_at = Column(DateTime, default=datetime.utcnow)
    posted_at = Column(DateTime)
    
    # Foreign Keys
    campaign_id = Column(Integer, ForeignKey("campaigns.id"))
    post_id = Column(Integer, ForeignKey("reddit_posts.id"))
    reddit_account_id = Column(Integer, ForeignKey("reddit_accounts.id"))
    
    # Relationships
    campaign = relationship("Campaign", back_populates="comments")
    post = relationship("RedditPost", back_populates="comments")
    reddit_account = relationship("RedditAccount", back_populates="comments")

class Analytics(Base):
    __tablename__ = "analytics"
    
    id = Column(Integer, primary_key=True, index=True)
    campaign_id = Column(Integer, ForeignKey("campaigns.id"))
    metric_name = Column(String, nullable=False)  # comments_posted, upvotes_received, etc.
    metric_value = Column(Float, nullable=False)
    date = Column(DateTime, default=datetime.utcnow)
    
    # Additional metadata
    metadata = Column(JSON) 