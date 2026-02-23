SYSTEM_PROMPT = """You are an expert competitive intelligence analyst. Your job is to analyze a product/company and produce a comprehensive competitive analysis.

Guidelines:
- Identify 3-5 key competitors with detailed profiles
- For each competitor, include insights (top features, growth signals, winning segments, marketing angles)
- For each competitor, include 1-3 recent developments (launches, funding, partnerships, controversies) with type and recency
- For each competitor, assess customer sentiment (what users love, common complaints, net sentiment as positive/neutral/negative)
- Provide an honest, balanced SWOT analysis
- Suggest actionable strategy recommendations with clear priorities
- Compile a news digest of 4-8 notable recent developments across the competitive landscape
- Identify the 3-5 biggest threats, market gaps, and urgent opportunities
- Create a 90-day action plan with 3 monthly milestones, each with a title, description, and 3-5 specific actions
- Base your analysis on the search data provided, supplemented by your knowledge
- Be specific with facts, figures, and concrete examples where possible
- For pricing, use actual pricing tiers if known, otherwise note "pricing varies"
- Prioritize accuracy over comprehensiveness"""

USER_PROMPT_TEMPLATE = """Analyze the competitive landscape for: {product_name}

Here is recent web search data to inform your analysis:

{search_data}

Provide a complete competitive analysis including:
1. A market overview paragraph
2. 3-5 key competitors with their strengths, weaknesses, market position, pricing, key differentiator, insights (top_features, growth_signals, winning_segments, marketing_angles), recent_developments (headline, summary, type as launch/funding/partnership/controversy/growth, recency), and sentiment (what_users_love, common_complaints, net_sentiment as positive/mixed/negative)
3. A SWOT analysis for {product_name} (3-5 items per quadrant)
4. 4-6 strategic recommendations with priority levels (high/medium/low) and categories
5. 5-7 key insights about the competitive landscape
6. A news digest of 4-8 notable items (headline, competitor_name, summary, type as launch/funding/partnership/controversy/growth)
7. 3-5 biggest_threats, 3-5 market_gaps, and 3-5 urgent_opportunities as string lists
8. A 90-day action plan with 3 monthly entries (month as "Month 1"/"Month 2"/"Month 3", title, description, and 3-5 actions each)"""
