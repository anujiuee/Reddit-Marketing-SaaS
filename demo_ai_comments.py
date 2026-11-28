#!/usr/bin/env python3
"""
Demo script showing how the Reddit Marketing SaaS AI Comment Generator works.

This demonstrates the complete workflow:
1. Extract keywords from a website
2. Search Reddit for relevant posts
3. Generate AI comments with different strategies
4. Show safety checks and engagement predictions
"""

import asyncio
import json
from typing import Dict, List

# Mock the services since dependencies aren't installed yet
class MockKeywordExtractor:
    async def extract_from_url(self, url: str) -> Dict:
        # Simulated keyword extraction for vibeverse.co
        return {
            "keywords": [
                "virtual events", "event platform", "networking", 
                "video conferencing", "virtual meetups", "online events",
                "event tech", "startup events", "community building"
            ],
            "url": url,
            "method": "hybrid"
        }

class MockRedditService:
    async def search_posts(self, keywords: List[str]) -> List[Dict]:
        # Simulated Reddit posts for demonstration
        return [
            {
                "id": "abc123",
                "title": "Looking for a better virtual event platform - Zoom is getting expensive",
                "content": "Our startup has been using Zoom for virtual events but the costs are adding up. Looking for alternatives that can handle 100+ people and have good networking features. Any recommendations?",
                "subreddit": "startups",
                "author": "startup_founder_23",
                "score": 45,
                "num_comments": 12,
                "sentiment": "negative",
                "upvote_ratio": 0.89
            },
            {
                "id": "def456", 
                "title": "Just hosted an amazing virtual networking event!",
                "content": "We organized a virtual networking event for our community and it went so well! The platform we used had great breakout rooms and people actually made real connections. Virtual events can work if done right!",
                "subreddit": "entrepreneur",
                "author": "event_organizer_pro",
                "score": 78,
                "num_comments": 23,
                "sentiment": "positive",
                "upvote_ratio": 0.94
            },
            {
                "id": "ghi789",
                "title": "What features are most important for virtual event platforms?",
                "content": "I'm researching different virtual event platforms for our company. What features do you think are most important? Video quality? Networking tools? Ease of use?",
                "subreddit": "remotework",
                "author": "curious_researcher",
                "score": 23,
                "num_comments": 8,
                "sentiment": "neutral",
                "upvote_ratio": 0.85
            }
        ]

class MockAICommentGenerator:
    def __init__(self):
        self.strategies = {
            "educational": self._generate_educational,
            "promotional": self._generate_promotional,
            "counter_negative": self._generate_counter_negative,
            "supportive": self._generate_supportive,
            "question_based": self._generate_question_based
        }
    
    async def generate_comment(self, post_data: Dict, business_info: Dict, strategy: str = "educational") -> Dict:
        """Generate a mock AI comment based on the strategy"""
        
        comment_generator = self.strategies.get(strategy, self._generate_educational)
        comment = comment_generator(post_data, business_info)
        
        return {
            "comment": comment,
            "strategy": strategy,
            "sentiment_target": post_data.get("sentiment", "neutral"),
            "post_title": post_data.get("title", ""),
            "subreddit": post_data.get("subreddit", ""),
            "confidence_score": 0.85,
            "safety_flags": self._safety_check(comment),
            "char_count": len(comment),
            "estimated_engagement": {
                "estimated_upvotes": 3,
                "estimated_replies": 1,
                "engagement_multiplier": 1.2
            },
            "variations": [
                "Alternative version of the comment...",
                "Another variation with different tone..."
            ]
        }
    
    def _generate_educational(self, post_data: Dict, business_info: Dict) -> str:
        if "expensive" in post_data.get("content", "").lower():
            return """I've been through the same situation with rising platform costs. Here are some things that helped us evaluate alternatives:

1. **Total cost of ownership** - not just per-user pricing but setup fees, bandwidth costs, etc.
2. **Feature comparison** - make sure you're not losing critical functionality 
3. **Trial periods** - most platforms offer demos, definitely test with your actual use case
4. **Scalability** - consider future growth, not just current needs

We ended up switching to a platform that specialized in networking features and it actually improved our event engagement. The cost savings were a bonus but the better user experience was the real win.

What specific features are most important for your events? Happy to share more specifics if helpful!"""
        
        elif "networking" in post_data.get("content", "").lower():
            return """Great question! From organizing dozens of virtual events, here's what I've learned matters most:

**Essential features:**
- **Breakout rooms** that people can easily join/leave
- **Chat functionality** with private messaging options  
- **Interactive elements** like polls, Q&A, whiteboards
- **Mobile compatibility** - huge portion of attendees join from phones
- **Recording capabilities** for post-event content

**Nice-to-haves:**
- Virtual backgrounds/branding options
- Integration with your existing tools (CRM, calendar, etc.)
- Analytics on attendee engagement
- Networking matching algorithms

The platform choice really depends on your audience size and event style. What type of events are you planning? That would help narrow down the recommendations."""
        
        else:
            return """Virtual events can definitely work well when executed thoughtfully! The key factors I've seen make the biggest difference:

**Engagement strategies:**
- Keep sessions shorter (45 min max)
- Build in interactive elements every 10-15 minutes  
- Use breakout rooms for networking
- Have clear calls-to-action

**Technical considerations:**
- Platform reliability is non-negotiable
- Audio quality > video quality
- Have tech support readily available
- Test everything beforehand with real users

**Community building:**
- Create spaces for informal conversation
- Follow up post-event with content/connections
- Consider hybrid formats for local attendees

The tools are definitely getting better. What type of events are you looking to host?"""

    def _generate_promotional(self, post_data: Dict, business_info: Dict) -> str:
        return """I totally get the cost concern with Zoom - we faced the same issue when our events started growing. 

After trying several platforms, we found one that specifically focuses on networking and community building rather than just video calls. The pricing was more reasonable and the networking features were actually better than what we had before.

The platform we use now has built-in icebreakers, smart networking matching, and really smooth breakout room transitions. Our attendee satisfaction scores went up significantly, and we're saving about 40% on platform costs.

If you want to check it out, it's called VibeVerse - they offer free trials and their support team is really helpful with setup. Not sure if it fits your specific needs but might be worth a look?

What size events are you typically running? That usually determines which platforms work best."""

    def _generate_counter_negative(self, post_data: Dict, business_info: Dict) -> str:
        return """I completely understand the frustration with rising costs - we went through the exact same thing last year and it was really stressful trying to find alternatives that wouldn't compromise our event quality.

The good news is there are actually some really solid alternatives out there now. The virtual event space has improved dramatically in the past couple years, especially for networking-focused platforms.

Some things that helped us evaluate options:
- Look beyond just the big names (Zoom, WebEx, etc.)
- Test platforms with your actual audience size
- Factor in the networking capabilities - this can make or break virtual events
- Consider platforms that specialize in events vs general video conferencing

We ended up switching to a platform called VibeVerse that was built specifically for networking events. Not only did we save money, but our attendee engagement actually improved because the networking tools were so much better.

Don't lose hope! There are definitely cost-effective solutions that can work well. Happy to share more details about our evaluation process if that would help."""

    def _generate_supportive(self, post_data: Dict, business_info: Dict) -> str:
        return """That's awesome to hear! It sounds like you really nailed the virtual event experience. The breakout rooms make such a huge difference - it's amazing how much more connected people feel when they can have those smaller group conversations.

You're absolutely right that virtual events can work incredibly well when done thoughtfully. The platform choice is huge, but so is the event design and facilitation.

What platform did you end up using? I'm always curious to hear about success stories because so many people are still skeptical about virtual networking. Your experience could really help other event organizers who are on the fence.

The fact that people made real connections is the ultimate measure of success. That's exactly what we aim for with our virtual events too. Any specific networking activities or features that seemed to work particularly well?"""

    def _generate_question_based(self, post_data: Dict, business_info: Dict) -> str:
        return """Really thoughtful question! The feature priorities definitely depend on your specific use case, but I've found these questions help narrow it down:

**About your audience:**
- How tech-savvy are your typical attendees?
- Are they joining primarily from desktop or mobile?
- What's your typical event size?

**About your goals:**
- Is networking the primary purpose or content delivery?
- Do you need detailed analytics/reporting?
- How important is post-event engagement?

**About your resources:**
- What's your setup/admin time availability?
- Do you need integration with existing tools?
- What's your budget range?

From running events on various platforms, I've learned that "ease of use" often trumps fancy features. People will forgive missing bells and whistles but not if they can't figure out how to join a breakout room!

What type of events are you planning to host? And what's been your biggest pain point with current solutions? That context would help give more targeted recommendations."""

    def _safety_check(self, comment: str) -> List[str]:
        """Mock safety check"""
        flags = []
        
        if comment.count("VibeVerse") > 1:
            flags.append("multiple_brand_mentions")
        
        promotional_words = ["buy", "purchase", "sale", "discount"]
        if any(word in comment.lower() for word in promotional_words):
            flags.append("promotional_language")
            
        return flags

async def main():
    """Demonstrate the complete Reddit marketing workflow"""
    
    print("🚀 Reddit Marketing SaaS - AI Comment Generation Demo")
    print("=" * 60)
    
    # Business information
    business_info = {
        "name": "VibeVerse",
        "description": "Virtual event platform focused on networking and community building",
        "url": "https://vibeverse.co",
        "key_benefits": ["Better networking tools", "Cost-effective pricing", "Easy setup"]
    }
    
    print(f"\n📊 Business: {business_info['name']}")
    print(f"Description: {business_info['description']}")
    
    # Step 1: Extract keywords
    print(f"\n🔍 Step 1: Extracting keywords from {business_info['url']}")
    keyword_extractor = MockKeywordExtractor()
    keyword_result = await keyword_extractor.extract_from_url(business_info['url'])
    
    print(f"Extracted keywords: {', '.join(keyword_result['keywords'])}")
    
    # Step 2: Search Reddit for relevant posts
    print(f"\n🔎 Step 2: Searching Reddit for relevant posts...")
    reddit_service = MockRedditService()
    posts = await reddit_service.search_posts(keyword_result['keywords'])
    
    print(f"Found {len(posts)} relevant posts")
    
    # Step 3: Generate AI comments for each post
    print(f"\n🤖 Step 3: Generating AI comments with different strategies")
    ai_generator = MockAICommentGenerator()
    
    strategies = ["educational", "promotional", "counter_negative", "supportive", "question_based"]
    
    for i, post in enumerate(posts):
        strategy = strategies[i % len(strategies)]
        
        print(f"\n" + "─" * 80)
        print(f"📝 POST #{i+1} - r/{post['subreddit']}")
        print(f"Title: {post['title']}")
        print(f"Sentiment: {post['sentiment']} | Score: {post['score']} | Comments: {post['num_comments']}")
        print(f"Strategy: {strategy.upper()}")
        
        result = await ai_generator.generate_comment(post, business_info, strategy)
        
        print(f"\n💬 Generated Comment ({result['char_count']} chars):")
        print(f"\"{result['comment'][:200]}{'...' if len(result['comment']) > 200 else ''}\"")
        
        print(f"\n📈 Analysis:")
        print(f"  • Confidence Score: {result['confidence_score']:.2f}")
        print(f"  • Safety Flags: {result['safety_flags'] if result['safety_flags'] else 'None'}")
        print(f"  • Estimated Engagement: {result['estimated_engagement']['estimated_upvotes']} upvotes, {result['estimated_engagement']['estimated_replies']} replies")
        
        if i == 0:  # Show full comment for first example
            print(f"\n📄 Full Comment:")
            print(f'"""\n{result["comment"]}\n"""')
    
    print(f"\n" + "=" * 60)
    print("✅ Demo Complete!")
    print("\nThis demonstrates how the Reddit Marketing SaaS:")
    print("• Extracts relevant keywords from your business")
    print("• Finds Reddit posts where your audience discusses related topics") 
    print("• Generates contextual, authentic comments using AI")
    print("• Adapts strategy based on post sentiment and context")
    print("• Provides safety checks and engagement predictions")
    print("\nNext steps: Set up the full environment and integrate with real APIs!")

if __name__ == "__main__":
    asyncio.run(main()) 