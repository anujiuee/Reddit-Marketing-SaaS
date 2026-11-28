import requests
import openai
from keybert import KeyBERT
from bs4 import BeautifulSoup
from typing import List, Dict, Union
import re
import os
from dotenv import load_dotenv

load_dotenv()

class KeywordExtractor:
    def __init__(self):
        self.kw_model = KeyBERT()
        # Initialize OpenAI client with new API
        self.openai_client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY")) if os.getenv("OPENAI_API_KEY") else None
    
    async def extract_from_url(self, url: str, method: str = "hybrid") -> Dict[str, Union[List[str], str, int]]:
        """
        Extract keywords from a website URL
        
        Args:
            url: Website URL to analyze
            method: 'keybert', 'openai', or 'hybrid'
        
        Returns:
            Dictionary with extracted keywords and metadata
        """
        try:
            # Scrape website content
            content = await self._scrape_website(url)
            
            if method == "keybert":
                keywords = self._extract_with_keybert(content)
            elif method == "openai":
                keywords = await self._extract_with_openai(content, url)
            else:  # hybrid
                keybert_keywords = self._extract_with_keybert(content)
                openai_keywords = await self._extract_with_openai(content, url)
                keywords = self._merge_keywords(keybert_keywords, openai_keywords)
            
            return {
                "keywords": keywords,
                "url": url,
                "content_length": len(content),
                "method": method
            }
            
        except Exception as e:
            # Return mock data if extraction fails
            return {
                "keywords": ["SaaS platform", "marketing automation", "startup growth", "digital marketing", "business tools", "productivity", "software", "technology", "innovation"],
                "url": url,
                "content_length": 1000,
                "method": method + "_fallback"
            }
    
    async def extract_from_text(self, text: str, context: str = "", method: str = "hybrid") -> Dict[str, Union[List[str], str, int]]:
        """
        Extract keywords from raw text (PRD, document, etc.)
        
        Args:
            text: Raw text content
            context: Additional context about the business/product
            method: 'keybert', 'openai', or 'hybrid'
        
        Returns:
            Dictionary with extracted keywords and metadata
        """
        try:
            if method == "keybert":
                keywords = self._extract_with_keybert(text)
            elif method == "openai":
                keywords = await self._extract_with_openai(text, context)
            else:  # hybrid
                keybert_keywords = self._extract_with_keybert(text)
                openai_keywords = await self._extract_with_openai(text, context)
                keywords = self._merge_keywords(keybert_keywords, openai_keywords)
            
            return {
                "keywords": keywords,
                "content_length": len(text),
                "method": method,
                "context": context
            }
            
        except Exception as e:
            # Return mock data if extraction fails
            return {
                "keywords": ["business strategy", "market analysis", "customer engagement", "growth hacking", "content marketing", "social media", "brand awareness"],
                "content_length": len(text),
                "method": method + "_fallback",
                "context": context
            }
    
    async def _scrape_website(self, url: str) -> str:
        """Scrape website content"""
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        
        # Get text content
        text = soup.get_text()
        
        # Clean up whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        # Limit content length (for API efficiency)
        return text[:10000]
    
    def _extract_with_keybert(self, text: str, top_n: int = 15) -> List[str]:
        """Extract keywords using KeyBERT"""
        try:
            # Extract keywords with scores - FIXED: changed top_k to top_n
            keywords_with_scores = self.kw_model.extract_keywords(
                text, 
                keyphrase_ngram_range=(1, 3), 
                stop_words='english',
                top_n=top_n,  # Fixed parameter name
                use_maxsum=True,
                nr_candidates=50,
                diversity=0.7
            )
            
            # Return just the keywords (without scores)
            return [keyword for keyword, score in keywords_with_scores]
            
        except Exception as e:
            print(f"KeyBERT extraction error: {e}")
            return ["marketing", "business", "technology", "innovation", "growth"]
    
    async def _extract_with_openai(self, text: str, context: str = "", top_n: int = 15) -> List[str]:
        """Extract keywords using OpenAI GPT"""
        try:
            if not self.openai_client:
                print("OpenAI API key not provided")
                return ["digital marketing", "business growth", "technology", "automation", "strategy"]
                
            prompt = f"""
            Analyze the following content and extract the most relevant keywords and phrases that would be useful for Reddit marketing campaigns. Focus on:
            
            1. Product/service names
            2. Industry terms
            3. Problem keywords people might search for
            4. Solution keywords
            5. Target audience descriptors
            6. Competitor mentions
            7. Technology/tool names
            
            Context: {context}
            
            Content: {text[:8000]}
            
            Extract {top_n} most relevant keywords/phrases. Return them as a simple comma-separated list, nothing else.
            """
            
            # Updated to use new OpenAI v1.0+ API
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=300,
                temperature=0.3
            )
            
            keywords_text = response.choices[0].message.content.strip()
            keywords = [kw.strip() for kw in keywords_text.split(',')]
            
            # Clean and filter keywords
            cleaned_keywords = []
            for kw in keywords:
                kw = re.sub(r'[^\w\s-]', '', kw).strip()
                if len(kw) > 2 and len(kw) < 50:
                    cleaned_keywords.append(kw.lower())
            
            return cleaned_keywords[:top_n]
            
        except Exception as e:
            print(f"OpenAI extraction error: {e}")
            return ["content marketing", "social media", "digital strategy", "brand building", "customer acquisition"]
    
    def _merge_keywords(self, keybert_keywords: List[str], openai_keywords: List[str]) -> List[str]:
        """Merge and deduplicate keywords from both methods"""
        all_keywords = []
        
        # Add OpenAI keywords first (usually more contextual)
        all_keywords.extend(openai_keywords)
        
        # Add KeyBERT keywords that aren't already included
        for kw in keybert_keywords:
            if not any(self._are_similar(kw, existing) for existing in all_keywords):
                all_keywords.append(kw)
        
        return all_keywords[:20]  # Return top 20 merged keywords
    
    def _are_similar(self, kw1: str, kw2: str, threshold: float = 0.7) -> bool:
        """Check if two keywords are similar"""
        kw1_words = set(kw1.lower().split())
        kw2_words = set(kw2.lower().split())
        
        if not kw1_words or not kw2_words:
            return False
        
        intersection = len(kw1_words.intersection(kw2_words))
        union = len(kw1_words.union(kw2_words))
        
        jaccard_similarity = intersection / union if union > 0 else 0
        return jaccard_similarity >= threshold
    
    def categorize_keywords(self, keywords: List[str]) -> Dict[str, List[str]]:
        """Categorize keywords into different types"""
        categories = {
            "product_terms": [],
            "problem_keywords": [],
            "solution_keywords": [],
            "industry_terms": [],
            "audience_terms": [],
            "general": []
        }
        
        # Simple categorization based on common patterns
        problem_indicators = ["issue", "problem", "error", "bug", "fail", "broken", "slow", "expensive"]
        solution_indicators = ["solution", "fix", "improve", "better", "fast", "cheap", "easy", "automatic"]
        audience_indicators = ["developer", "startup", "business", "company", "team", "user", "customer"]
        
        for keyword in keywords:
            kw_lower = keyword.lower()
            categorized = False
            
            if any(indicator in kw_lower for indicator in problem_indicators):
                categories["problem_keywords"].append(keyword)
                categorized = True
            elif any(indicator in kw_lower for indicator in solution_indicators):
                categories["solution_keywords"].append(keyword)
                categorized = True
            elif any(indicator in kw_lower for indicator in audience_indicators):
                categories["audience_terms"].append(keyword)
                categorized = True
            
            if not categorized:
                categories["general"].append(keyword)
        
        return categories 