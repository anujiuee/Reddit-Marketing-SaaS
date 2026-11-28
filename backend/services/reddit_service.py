import praw
import asyncio
import time
from typing import List, Dict, Optional
from datetime import datetime, timezone
import re
import os
from dotenv import load_dotenv

load_dotenv()

class RedditService:
    def __init__(self, client_id: str, client_secret: str, username: Optional[str] = None, password: Optional[str] = None):
        self.reddit = praw.Reddit(
            client_id=client_id,
            client_secret=client_secret,
            username=username,
            password=password,
            user_agent="RedditMarketingSaaS:v1.0 (by u/YourUsername)"
        )
        self.last_request_time = 0
        self.rate_limit_delay = 2  # Seconds between requests
    
    async def search_posts(self, keywords: List[str], subreddits: Optional[List[str]] = None, 
                          sort: str = "new", limit: int = 50, time_filter: str = "week") -> List[Dict]:
        """
        Search Reddit for posts containing keywords
        
        Args:
            keywords: List of keywords to search for
            subreddits: List of subreddits to search (None for all)
            sort: Sort method (new, hot, top, relevance)
            limit: Maximum posts to return
            time_filter: Time filter (hour, day, week, month, year, all)
        
        Returns:
            List of post dictionaries with metadata
        """
        posts = []
        
        try:
            for keyword in keywords:
                await self._rate_limit()
                
                if subreddits:
                    # Search specific subreddits
                    for subreddit_name in subreddits:
                        subreddit = self.reddit.subreddit(subreddit_name)
                        subreddit_posts = self._search_subreddit(
                            subreddit, keyword, sort, limit // len(keywords) // len(subreddits), time_filter
                        )
                        posts.extend(subreddit_posts)
                else:
                    # Global search across all subreddits
                    global_posts = self._search_global(keyword, sort, limit // len(keywords), time_filter)
                    posts.extend(global_posts)
        
        except Exception as e:
            print(f"Error searching Reddit: {e}")
        
        # Remove duplicates and sort by relevance
        unique_posts = self._deduplicate_posts(posts)
        return self._calculate_relevance_scores(unique_posts, keywords)[:limit]
    
    def _search_subreddit(self, subreddit, query: str, sort: str, limit: int, time_filter: str) -> List[Dict]:
        """Search within a specific subreddit"""
        posts = []
        
        try:
            if sort == "new":
                search_results = subreddit.search(query, sort="new", limit=limit, time_filter=time_filter)
            elif sort == "hot":
                search_results = subreddit.hot(limit=limit)
            elif sort == "top":
                search_results = subreddit.top(time_filter=time_filter, limit=limit)
            else:
                search_results = subreddit.search(query, sort="relevance", limit=limit, time_filter=time_filter)
            
            for post in search_results:
                posts.append(self._extract_post_data(post, query))
                
        except Exception as e:
            print(f"Error searching subreddit {subreddit}: {e}")
        
        return posts
    
    def _search_global(self, query: str, sort: str, limit: int, time_filter: str) -> List[Dict]:
        """Search across all Reddit"""
        posts = []
        
        try:
            if sort == "new":
                search_results = self.reddit.subreddit("all").search(query, sort="new", limit=limit, time_filter=time_filter)
            elif sort == "hot":
                search_results = self.reddit.subreddit("all").hot(limit=limit)
            elif sort == "top":
                search_results = self.reddit.subreddit("all").top(time_filter=time_filter, limit=limit)
            else:
                search_results = self.reddit.subreddit("all").search(query, sort="relevance", limit=limit, time_filter=time_filter)
            
            for post in search_results:
                posts.append(self._extract_post_data(post, query))
                
        except Exception as e:
            print(f"Error in global search: {e}")
        
        return posts
    
    def _extract_post_data(self, post, search_query: str) -> Dict:
        """Extract relevant data from a Reddit post"""
        try:
            return {
                "id": post.id,
                "title": post.title,
                "content": post.selftext if hasattr(post, 'selftext') else "",
                "url": post.url,
                "permalink": f"https://reddit.com{post.permalink}",
                "subreddit": str(post.subreddit),
                "author": str(post.author) if post.author else "[deleted]",
                "score": post.score,
                "upvote_ratio": post.upvote_ratio,
                "num_comments": post.num_comments,
                "created_utc": datetime.fromtimestamp(post.created_utc, tz=timezone.utc),
                "is_video": post.is_video,
                "over_18": post.over_18,
                "search_query": search_query,
                "sentiment": self._analyze_sentiment(post.title + " " + (post.selftext if hasattr(post, 'selftext') else "")),
                "relevance_score": 0  # Will be calculated later
            }
        except Exception as e:
            print(f"Error extracting post data: {e}")
            return {}
    
    def _analyze_sentiment(self, text: str) -> str:
        """Simple sentiment analysis based on keywords"""
        if not text:
            return "neutral"
        
        text_lower = text.lower()
        
        positive_words = ["great", "awesome", "excellent", "amazing", "love", "best", "perfect", "fantastic", "wonderful"]
        negative_words = ["terrible", "awful", "horrible", "hate", "worst", "bad", "sucks", "disappointing", "frustrating"]
        
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        if positive_count > negative_count:
            return "positive"
        elif negative_count > positive_count:
            return "negative"
        else:
            return "neutral"
    
    def _calculate_relevance_scores(self, posts: List[Dict], keywords: List[str]) -> List[Dict]:
        """Calculate relevance scores for posts based on keyword matches"""
        for post in posts:
            score = 0
            text = (post.get("title", "") + " " + post.get("content", "")).lower()
            
            for keyword in keywords:
                keyword_lower = keyword.lower()
                # Count keyword occurrences
                score += text.count(keyword_lower) * 10
                
                # Bonus for title matches
                if keyword_lower in post.get("title", "").lower():
                    score += 20
                
                # Bonus for exact phrase matches
                if keyword_lower in text:
                    score += 5
            
            # Bonus for engagement
            score += min(post.get("score", 0) / 10, 50)
            score += min(post.get("num_comments", 0) / 5, 30)
            
            post["relevance_score"] = score
        
        return sorted(posts, key=lambda x: x["relevance_score"], reverse=True)
    
    def _deduplicate_posts(self, posts: List[Dict]) -> List[Dict]:
        """Remove duplicate posts based on ID"""
        seen_ids = set()
        unique_posts = []
        
        for post in posts:
            if post.get("id") and post["id"] not in seen_ids:
                seen_ids.add(post["id"])
                unique_posts.append(post)
        
        return unique_posts
    
    async def post_comment(self, post_id: str, comment_text: str) -> Dict:
        """
        Post a comment to a Reddit post
        
        Args:
            post_id: Reddit post ID
            comment_text: Comment content
        
        Returns:
            Dictionary with posting result
        """
        try:
            await self._rate_limit()
            
            submission = self.reddit.submission(id=post_id)
            comment = submission.reply(comment_text)
            
            return {
                "success": True,
                "comment_id": comment.id,
                "comment_url": f"https://reddit.com{comment.permalink}",
                "posted_at": datetime.now(timezone.utc)
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "attempted_at": datetime.now(timezone.utc)
            }
    
    async def get_post_comments(self, post_id: str, limit: int = 50) -> List[Dict]:
        """Get existing comments from a post"""
        try:
            await self._rate_limit()
            
            submission = self.reddit.submission(id=post_id)
            submission.comments.replace_more(limit=0)
            
            comments = []
            for comment in submission.comments.list()[:limit]:
                comments.append({
                    "id": comment.id,
                    "body": comment.body,
                    "author": str(comment.author) if comment.author else "[deleted]",
                    "score": comment.score,
                    "created_utc": datetime.fromtimestamp(comment.created_utc, tz=timezone.utc)
                })
            
            return comments
            
        except Exception as e:
            print(f"Error getting comments: {e}")
            return []
    
    async def _rate_limit(self):
        """Implement rate limiting to avoid Reddit API limits"""
        current_time = time.time()
        time_since_last = current_time - self.last_request_time
        
        if time_since_last < self.rate_limit_delay:
            await asyncio.sleep(self.rate_limit_delay - time_since_last)
        
        self.last_request_time = time.time()
    
    def get_subreddit_info(self, subreddit_name: str) -> Dict:
        """Get information about a subreddit"""
        try:
            subreddit = self.reddit.subreddit(subreddit_name)
            return {
                "name": subreddit.display_name,
                "title": subreddit.title,
                "description": subreddit.public_description,
                "subscribers": subreddit.subscribers,
                "active_users": subreddit.active_user_count,
                "created_utc": datetime.fromtimestamp(subreddit.created_utc, tz=timezone.utc),
                "over_18": subreddit.over18
            }
        except Exception as e:
            return {"error": str(e)}
    
    def check_account_health(self) -> Dict:
        """Check the health and status of the Reddit account"""
        try:
            user = self.reddit.user.me()
            return {
                "username": user.name,
                "karma": {
                    "link": user.link_karma,
                    "comment": user.comment_karma,
                    "total": user.link_karma + user.comment_karma
                },
                "account_created": datetime.fromtimestamp(user.created_utc, tz=timezone.utc),
                "verified": user.verified,
                "has_premium": user.is_gold,
                "is_suspended": user.is_suspended if hasattr(user, 'is_suspended') else False
            }
        except Exception as e:
            return {"error": str(e), "account_accessible": False} 