import openai
import random
from typing import Dict, List, Optional
from enum import Enum
import re
import os
from dotenv import load_dotenv

load_dotenv()

class CommentStrategy(Enum):
    PROMOTIONAL = "promotional"          # Direct but tasteful promotion
    EDUCATIONAL = "educational"         # Provide value, subtle mention
    COUNTER_NEGATIVE = "counter_negative"  # Address negative sentiment
    SUPPORTIVE = "supportive"          # Support positive sentiment
    QUESTION_BASED = "question_based"   # Ask engaging questions

class SentimentType(Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"

class AICommentGenerator:
    def __init__(self):
        openai.api_key = os.getenv("OPENAI_API_KEY")
        self.max_comment_length = 500
        self.min_comment_length = 50
    
    async def generate_comment(self, 
                             post_data: Dict, 
                             business_info: Dict,
                             strategy: CommentStrategy = CommentStrategy.EDUCATIONAL,
                             custom_instructions: str = "") -> Dict:
        """
        Generate an AI comment for a Reddit post
        
        Args:
            post_data: Dictionary containing post title, content, sentiment, etc.
            business_info: Information about the business (name, description, URL)
            strategy: Comment strategy to use
            custom_instructions: Additional instructions for comment generation
        
        Returns:
            Dictionary with generated comment and metadata
        """
        try:
            # Determine optimal strategy based on post sentiment if not specified
            if not strategy:
                strategy = self._determine_strategy(post_data.get("sentiment", "neutral"))
            
            # Generate the comment based on strategy
            prompt = self._build_prompt(post_data, business_info, strategy, custom_instructions)
            
            response = await openai.ChatCompletion.acreate(
                model="gpt-4",  # Use GPT-4 for better quality
                messages=[
                    {"role": "system", "content": self._get_system_prompt()},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=200,
                temperature=0.7,
                presence_penalty=0.1,
                frequency_penalty=0.1
            )
            
            raw_comment = response.choices[0].message.content.strip()
            
            # Post-process and validate the comment
            processed_comment = self._process_comment(raw_comment, business_info)
            
            # Generate multiple variations
            variations = await self._generate_variations(prompt, processed_comment)
            
            return {
                "comment": processed_comment,
                "variations": variations,
                "strategy": strategy.value,
                "sentiment_target": post_data.get("sentiment", "neutral"),
                "post_title": post_data.get("title", ""),
                "subreddit": post_data.get("subreddit", ""),
                "confidence_score": self._calculate_confidence(processed_comment, post_data),
                "safety_flags": self._safety_check(processed_comment),
                "char_count": len(processed_comment),
                "estimated_engagement": self._estimate_engagement(processed_comment, post_data)
            }
            
        except Exception as e:
            return {
                "error": str(e),
                "strategy": strategy.value if strategy else "unknown",
                "success": False
            }
    
    def _get_system_prompt(self) -> str:
        """Get the system prompt for the AI model"""
        return """You are an expert Reddit community manager and content creator. Your goal is to create authentic, valuable comments that naturally fit into Reddit conversations while occasionally promoting relevant products/services.

Key principles:
1. AUTHENTICITY: Sound like a real person, not a marketing bot
2. VALUE-FIRST: Provide genuine help before any promotion
3. COMMUNITY-AWARE: Respect subreddit culture and rules
4. SUBTLE: Promotion should feel natural, not forced
5. ENGAGING: Encourage replies and discussion
6. HONEST: Never make false claims or promises

Guidelines:
- Use casual, conversational tone
- Include personal experience when relevant
- Ask questions to engage
- Provide actionable advice
- Be empathetic and helpful
- Avoid obvious marketing language
- Keep comments concise but informative
- Use Reddit formatting (like **bold** or *italics*) sparingly
"""

    def _build_prompt(self, post_data: Dict, business_info: Dict, 
                     strategy: CommentStrategy, custom_instructions: str) -> str:
        """Build the prompt for comment generation"""
        
        base_prompt = f"""
Generate a Reddit comment for this post:

**Post Title:** {post_data.get('title', 'N/A')}
**Post Content:** {post_data.get('content', 'N/A')[:1000]}...
**Subreddit:** r/{post_data.get('subreddit', 'N/A')}
**Post Sentiment:** {post_data.get('sentiment', 'neutral')}
**Number of existing comments:** {post_data.get('num_comments', 0)}

**Business Information:**
- Name: {business_info.get('name', 'N/A')}
- Description: {business_info.get('description', 'N/A')}
- URL: {business_info.get('url', 'N/A')}
- Key Benefits: {business_info.get('key_benefits', 'N/A')}

**Strategy:** {strategy.value}
"""
        
        if strategy == CommentStrategy.PROMOTIONAL:
            strategy_instructions = """
Create a comment that subtly promotes the business while providing value. Structure:
1. Acknowledge the post/problem
2. Share relevant experience or insight
3. Naturally mention the business solution
4. Provide additional value or next steps
Be helpful first, promotional second.
"""
        
        elif strategy == CommentStrategy.EDUCATIONAL:
            strategy_instructions = """
Create an educational comment that teaches something valuable. Structure:
1. Address the question/topic directly
2. Provide detailed, actionable advice
3. Optionally mention the business as one of several solutions
4. Include additional resources or tips
Focus 90% on value, 10% on subtle promotion.
"""
        
        elif strategy == CommentStrategy.COUNTER_NEGATIVE:
            strategy_instructions = """
The post has negative sentiment. Create a comment that:
1. Acknowledges their frustration empathetically
2. Shares a similar experience or understanding
3. Provides constructive solutions or alternatives
4. If relevant, mention how the business addresses this pain point
5. End with encouragement or positive outlook
Be supportive and solution-focused.
"""
        
        elif strategy == CommentStrategy.SUPPORTIVE:
            strategy_instructions = """
The post has positive sentiment. Create a comment that:
1. Celebrates their success/positive experience
2. Adds value by sharing related insights
3. Builds on their positive momentum
4. Subtly mentions relevant business capabilities
5. Encourages continued success
Be enthusiastic and encouraging.
"""
        
        elif strategy == CommentStrategy.QUESTION_BASED:
            strategy_instructions = """
Create a comment that starts conversations:
1. Ask thoughtful, relevant questions
2. Share brief personal experience to build credibility
3. Provide initial insights to demonstrate knowledge
4. Optionally mention business resources for deeper help
5. Encourage others to share their experiences
Focus on engagement and community building.
"""
        
        full_prompt = base_prompt + strategy_instructions
        
        if custom_instructions:
            full_prompt += f"\n**Additional Instructions:** {custom_instructions}"
        
        full_prompt += f"""

**Requirements:**
- Length: {self.min_comment_length}-{self.max_comment_length} characters
- Tone: Conversational, helpful, authentic
- No obvious marketing language
- Include relevant personal touch
- End with a question or call for engagement when appropriate
- Follow Reddit etiquette

Generate the comment now:
"""
        
        return full_prompt
    
    async def _generate_variations(self, original_prompt: str, base_comment: str) -> List[str]:
        """Generate 2-3 variations of the comment"""
        variations = []
        
        try:
            for i in range(2):
                variation_prompt = original_prompt + f"""

The original comment was: "{base_comment}"

Generate a different variation that:
- Maintains the same strategy and helpfulness
- Uses different wording and examples
- Has a slightly different personality/approach
- Is still authentic and valuable

Variation #{i+1}:
"""
                
                response = await openai.ChatCompletion.acreate(
                    model="gpt-3.5-turbo",  # Use cheaper model for variations
                    messages=[
                        {"role": "system", "content": self._get_system_prompt()},
                        {"role": "user", "content": variation_prompt}
                    ],
                    max_tokens=180,
                    temperature=0.8  # Higher temperature for more variation
                )
                
                variation = response.choices[0].message.content.strip()
                variations.append(self._process_comment(variation, {}))
                
        except Exception as e:
            print(f"Error generating variations: {e}")
        
        return variations
    
    def _determine_strategy(self, sentiment: str) -> CommentStrategy:
        """Determine the best strategy based on post sentiment"""
        if sentiment == SentimentType.POSITIVE.value:
            return random.choice([CommentStrategy.SUPPORTIVE, CommentStrategy.EDUCATIONAL])
        elif sentiment == SentimentType.NEGATIVE.value:
            return CommentStrategy.COUNTER_NEGATIVE
        else:  # neutral
            return random.choice([CommentStrategy.EDUCATIONAL, CommentStrategy.QUESTION_BASED])
    
    def _process_comment(self, raw_comment: str, business_info: Dict) -> str:
        """Post-process the generated comment"""
        # Remove quotes if AI wrapped the comment
        comment = raw_comment.strip().strip('"').strip("'")
        
        # Ensure proper length
        if len(comment) > self.max_comment_length:
            # Truncate at the last complete sentence
            sentences = comment.split('. ')
            truncated = ""
            for sentence in sentences:
                if len(truncated + sentence + '. ') <= self.max_comment_length:
                    truncated += sentence + '. '
                else:
                    break
            comment = truncated.strip()
        
        # Remove excessive promotional language
        spam_phrases = [
            "check out our", "visit our website", "buy now", "sign up today",
            "limited time offer", "click here", "download now"
        ]
        
        for phrase in spam_phrases:
            comment = re.sub(phrase, "", comment, flags=re.IGNORECASE)
        
        # Clean up formatting
        comment = re.sub(r'\s+', ' ', comment)  # Multiple spaces
        comment = re.sub(r'\.+', '.', comment)  # Multiple periods
        
        return comment.strip()
    
    def _safety_check(self, comment: str) -> List[str]:
        """Check for potential safety issues"""
        flags = []
        
        # Check for promotional spam
        promotional_count = 0
        promotional_words = ["buy", "purchase", "sale", "discount", "offer", "deal", "price"]
        for word in promotional_words:
            promotional_count += comment.lower().count(word)
        
        if promotional_count > 2:
            flags.append("high_promotional_content")
        
        # Check for link spam (though we're not including links)
        if comment.count("http") > 1:
            flags.append("multiple_links")
        
        # Check length
        if len(comment) < self.min_comment_length:
            flags.append("too_short")
        elif len(comment) > self.max_comment_length:
            flags.append("too_long")
        
        # Check for repetitive phrases
        words = comment.lower().split()
        word_freq = {}
        for word in words:
            word_freq[word] = word_freq.get(word, 0) + 1
        
        max_freq = max(word_freq.values()) if word_freq else 0
        if max_freq > 3:
            flags.append("repetitive_content")
        
        return flags
    
    def _calculate_confidence(self, comment: str, post_data: Dict) -> float:
        """Calculate confidence score for the comment quality"""
        score = 0.5  # Base score
        
        # Length appropriateness
        if self.min_comment_length <= len(comment) <= self.max_comment_length:
            score += 0.2
        
        # Engagement factors
        if "?" in comment:  # Asks questions
            score += 0.1
        
        # Value indicators
        value_words = ["help", "experience", "advice", "suggest", "recommend", "tip"]
        for word in value_words:
            if word in comment.lower():
                score += 0.05
        
        # Authenticity indicators
        personal_words = ["i", "my", "personally", "in my experience"]
        for word in personal_words:
            if word in comment.lower():
                score += 0.05
        
        # Relevance to post
        post_title = post_data.get("title", "").lower()
        post_words = set(post_title.split())
        comment_words = set(comment.lower().split())
        
        overlap = len(post_words.intersection(comment_words))
        if overlap > 2:
            score += 0.1
        
        return min(score, 1.0)
    
    def _estimate_engagement(self, comment: str, post_data: Dict) -> Dict:
        """Estimate potential engagement metrics"""
        base_score = post_data.get("score", 0)
        base_comments = post_data.get("num_comments", 0)
        
        # Engagement multipliers based on comment quality
        multiplier = 1.0
        
        if "?" in comment:
            multiplier += 0.3  # Questions drive engagement
        
        if len(comment) > 200:
            multiplier += 0.2  # Detailed comments get more attention
        
        if any(word in comment.lower() for word in ["experience", "personally", "i think"]):
            multiplier += 0.2  # Personal comments feel more authentic
        
        estimated_upvotes = max(1, int(base_score * 0.1 * multiplier))
        estimated_replies = max(0, int(base_comments * 0.05 * multiplier))
        
        return {
            "estimated_upvotes": estimated_upvotes,
            "estimated_replies": estimated_replies,
            "engagement_multiplier": multiplier
        }
    
    def generate_batch_comments(self, posts: List[Dict], business_info: Dict, 
                               strategy_mix: Optional[Dict[CommentStrategy, float]] = None) -> Dict:
        """Generate comments for multiple posts in batch"""
        if not strategy_mix:
            strategy_mix = {
                CommentStrategy.EDUCATIONAL: 0.4,
                CommentStrategy.PROMOTIONAL: 0.2,
                CommentStrategy.SUPPORTIVE: 0.2,
                CommentStrategy.QUESTION_BASED: 0.2
            }
        
        # Placeholder implementation - would be expanded for actual batch processing
        return {
            "total_posts": len(posts),
            "strategy_mix": {k.value: v for k, v in strategy_mix.items()},
            "status": "ready_for_processing"
        } 