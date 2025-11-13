"""Seed database with sample data for AgriFarma"""
from app import app, db
from models import User, Product, Post, Consultant, ForumPost, ForumReply
from werkzeug.security import generate_password_hash
from datetime import datetime

def seed_database():
    """Add sample data to the database"""
    
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()
        
        print("🌱 Seeding database with sample data...")
        
        # Create sample users
        users = []
        
        # Admin user
        admin = User(
            username='admin',
            email='admin@agrifarma.com',
            full_name='Admin User',
            is_admin=True,
            is_consultant=False
        )
        admin.set_password('admin123')
        users.append(admin)
        
        # Sample sellers
        seller1 = User(
            username='farmer_john',
            email='john@farm.com',
            full_name='John Farmer',
            bio='Experienced farmer with 15 years in agriculture',
            is_consultant=False
        )
        seller1.set_password('password123')
        users.append(seller1)
        
        seller2 = User(
            username='organic_farm',
            email='contact@organicfarm.com',
            full_name='Organic Farm Co.',
            bio='Premium organic agricultural products',
            is_consultant=False
        )
        seller2.set_password('password123')
        users.append(seller2)
        
        # Sample consultants
        consultant1 = User(
            username='khalid_mallah',
            email='khalid.mallah@example.com',
            full_name='Khalid Mallah',
            bio='PhD in Agricultural Science, Expert in crop management',
            is_consultant=True,
            profile_picture='https://via.placeholder.com/150?text=Khalid+M'
        )
        consultant1.set_password('password123')
        users.append(consultant1)
        
        consultant2 = User(
            username='abdul_malik',
            email='abdul.malik@example.com',
            full_name='Abdul Malik',
            bio='Soil scientist specializing in organic farming',
            is_consultant=True,
            profile_picture='https://via.placeholder.com/150?text=Abdul+M'
        )
        consultant2.set_password('password123')
        users.append(consultant2)
        
        # Regular user
        user1 = User(
            username='farmer_mike',
            email='mike@email.com',
            full_name='Mike Johnson',
            bio='Small farm owner learning new techniques',
            is_consultant=False
        )
        user1.set_password('password123')
        users.append(user1)
        
        db.session.add_all(users)
        db.session.commit()
        print(f"✅ Created {len(users)} users")
        
        # Create sample products
        products = [
            Product(
                title='Organic Wheat Seeds',
                description='Premium certified organic wheat seeds, perfect for sustainable farming. High yield variety.',
                price=45.99,
                category='Seeds',
                stock=100,
                seller_id=seller1.id,
                image_url='https://via.placeholder.com/400x300?text=Organic+Wheat+Seeds',
                location='rajo khanani bus stop, talhar, badin, sindh, pakistan'
            ),
            Product(
                title='NPK Fertilizer 15-15-15',
                description='Balanced NPK fertilizer suitable for most crops. Promotes healthy plant growth.',
                price=25.50,
                category='Fertilizers',
                stock=200,
                seller_id=seller2.id,
                image_url='https://via.placeholder.com/400x300?text=NPK+Fertilizer+15-15-15',
                location='rajo khanani bus stop, talhar, badin, sindh, pakistan'
            ),
            Product(
                title='Agricultural Hand Hoe',
                description='Durable steel hand hoe for garden cultivation. Lightweight and ergonomic handle.',
                price=12.99,
                category='Tools',
                stock=50,
                seller_id=seller1.id,
                image_url='https://via.placeholder.com/400x300?text=Hand+Hoe',
                location='rajo khanani bus stop, talhar, badin, sindh, pakistan'
            ),
            Product(
                title='Organic Vegetable Seeds Pack',
                description='Mixed pack of organic vegetable seeds including tomato, lettuce, carrot, and pepper.',
                price=18.75,
                category='Seeds',
                stock=75,
                seller_id=seller2.id,
                image_url='https://via.placeholder.com/400x300?text=Vegetable+Seeds+Pack',
                location='rajo khanani bus stop, talhar, badin, sindh, pakistan'
            ),
            Product(
                title='Drip Irrigation Kit',
                description='Complete drip irrigation system for small to medium farms. Easy installation.',
                price=89.99,
                category='Irrigation',
                stock=30,
                seller_id=seller2.id,
                image_url='https://via.placeholder.com/400x300?text=Drip+Irrigation+Kit',
                location='rajo khanani bus stop, talhar, badin, sindh, pakistan'
            ),
            Product(
                title='Organic Compost',
                description='Rich organic compost made from decomposed plant matter. Improves soil fertility.',
                price=22.00,
                category='Fertilizers',
                stock=150,
                seller_id=seller1.id,
                image_url='https://via.placeholder.com/400x300?text=Organic+Compost',
                location='rajo khanani bus stop, talhar, badin, sindh, pakistan'
            ),
            Product(
                title='Garden Sprayer (10L)',
                description='Manual pump sprayer for pesticides and fertilizers. Capacity 10 liters.',
                price=32.50,
                category='Tools',
                stock=40,
                seller_id=seller2.id,
                image_url='https://via.placeholder.com/400x300?text=Garden+Sprayer+10L',
                location='rajo khanani bus stop, talhar, badin, sindh, pakistan'
            ),
            Product(
                title='Rice Paddy Seeds',
                description='High-quality rice paddy seeds with excellent germination rate. Suitable for wet climate.',
                price=38.99,
                category='Seeds',
                stock=120,
                seller_id=seller1.id,
                image_url='https://via.placeholder.com/400x300?text=Rice+Paddy+Seeds',
                location='rajo khanani bus stop, talhar, badin, sindh, pakistan'
            ),
            Product(
                title='Corn/Maize Seeds Hybrid',
                description='Hybrid corn seeds for high yield production. Disease resistant variety.',
                price=35.00,
                category='Seeds',
                stock=90,
                seller_id=seller2.id,
                image_url='https://via.placeholder.com/400x300?text=Corn+Maize+Seeds+Hybrid',
                location='rajo khanani bus stop, talhar, badin, sindh, pakistan'
            ),
            Product(
                title='Mulch Film (Black)',
                description='UV-resistant black mulch film. Controls weeds and retains soil moisture.',
                price=19.99,
                category='Farming Supplies',
                stock=200,
                seller_id=seller1.id,
                image_url='https://via.placeholder.com/400x300?text=Mulch+Film+Black',
                location='rajo khanani bus stop, talhar, badin, sindh, pakistan'
            ),
            Product(
                title='Pesticide Neem Oil',
                description='Organic neem oil-based pesticide. Safe for humans and beneficial insects.',
                price=28.50,
                category='Pest Control',
                stock=60,
                seller_id=seller2.id,
                image_url='https://via.placeholder.com/400x300?text=Neem+Oil',
                location='rajo khanani bus stop, talhar, badin, sindh, pakistan'
            ),
            Product(
                title='Soil Testing Kit',
                description='Complete soil testing kit to check pH, nitrogen, phosphorus, and potassium levels.',
                price=55.99,
                category='Testing & Analysis',
                stock=25,
                seller_id=seller1.id,
                image_url='https://via.placeholder.com/400x300?text=Soil+Testing+Kit',
                location='rajo khanani bus stop, talhar, badin, sindh, pakistan'
            ),
        ]
        
        db.session.add_all(products)
        db.session.commit()
        print(f"✅ Created {len(products)} products")
        
        # Create consultant profiles
        consultants = [
            Consultant(
                user_id=consultant1.id,
                specialization='Crop Management & Pest Control',
                experience_years=20,
                consultation_fee=150.00,
                bio='Expert in organic farming and sustainable agriculture practices',
                availability='Monday to Friday, 9 AM - 5 PM',
                rating=4.8,
                reviews_count=42
            ),
            Consultant(
                user_id=consultant2.id,
                specialization='Soil Science & Fertility Management',
                experience_years=15,
                consultation_fee=120.00,
                bio='Specialist in soil analysis and organic farming methods',
                availability='Flexible',
                rating=4.9,
                reviews_count=38
            ),
        ]
        
        db.session.add_all(consultants)
        db.session.commit()
        print(f"✅ Created {len(consultants)} consultants")
        
        # Create forum posts related to agriculture
        forum_posts = [
            ForumPost(
                title='Best practices for organic wheat farming',
                content='I would like to know the best practices for growing organic wheat. What are the ideal soil conditions, watering schedule, and pest management strategies? I have a 5-hectare farm and want to transition to organic farming.',
                author_id=user1.id,
                category='Crop Management',
                views=45
            ),
            ForumPost(
                title='Dealing with nitrogen deficiency in rice paddies',
                content='My rice paddy shows signs of nitrogen deficiency. Leaves are turning yellow starting from the bottom. What are the quickest solutions? Should I apply urea or organic fertilizers? Need urgent advice.',
                author_id=user1.id,
                category='Pest & Disease Management',
                views=32
            ),
            ForumPost(
                title='Irrigation system setup for small farms',
                content='Thinking about installing a drip irrigation system on my 2-hectare farm. What are the pros and cons? How much initial investment is needed? Which system is best for corn and vegetables?',
                author_id=user1.id,
                category='Irrigation',
                views=67
            ),
            ForumPost(
                title='Composting methods for home gardeners',
                content='I started composting at home but the pile is not decomposing properly. Any tips on maintaining the right carbon-nitrogen ratio? How long should it take to get usable compost?',
                author_id=user1.id,
                category='Soil Management',
                views=28
            ),
            ForumPost(
                title='Market prices for agricultural products',
                content='Has anyone noticed the fluctuation in market prices lately? What factors are driving the prices up or down? Any advice on the best time to sell your produce?',
                author_id=user1.id,
                category='Market Information',
                views=54
            ),
            ForumPost(
                title='Organic pest control without chemicals',
                content='Looking for organic methods to control pests in my vegetable garden. What natural solutions have worked for you? Any recommendations for neem oil or other organic pesticides?',
                author_id=user1.id,
                category='Pest & Disease Management',
                views=41
            ),
            ForumPost(
                title='Crop rotation strategies',
                content='How do you plan your crop rotation? What sequence do you recommend for sustainable farming? I currently grow wheat and corn. What should be the rotation schedule?',
                author_id=user1.id,
                category='Crop Management',
                views=38
            ),
            ForumPost(
                title='Seed quality and germination rates',
                content='How do you test seed germination rates? What are signs of poor quality seeds? Should I buy certified seeds or local varieties? Price difference is significant.',
                author_id=user1.id,
                category='Seeds & Planting',
                views=25
            ),
        ]
        
        db.session.add_all(forum_posts)
        db.session.commit()
        print(f"✅ Created {len(forum_posts)} forum posts")
        
        # Create sample forum replies
        replies = [
            ForumReply(
                content='Great question! For organic wheat, ensure soil pH is 6.0-7.5. Use crop rotation with legumes. Plant in fall and harvest in summer. Water moderately - about 40-50mm total. For pest control, use integrated pest management with beneficial insects.',
                post_id=forum_posts[0].id,
                author_id=consultant1.id
            ),
            ForumReply(
                content='Yellow leaves starting from bottom definitely indicates nitrogen deficiency. Apply urea solution (2% concentration) immediately for quick results, then follow with organic compost for long-term solution.',
                post_id=forum_posts[1].id,
                author_id=consultant2.id
            ),
            ForumReply(
                content='I\'ve been using drip irrigation for 5 years. Best investment I made! Initial cost ~$500-1000 per hectare, but saves 60% water. Local supplier can help with setup. Highly recommended!',
                post_id=forum_posts[2].id,
                author_id=seller1.id
            ),
            ForumReply(
                content='Make sure your carbon-nitrogen ratio is 30:1. Layer brown materials (dry leaves, straw) with green (kitchen waste, grass). Should take 4-6 months to fully decompose if maintained properly.',
                post_id=forum_posts[3].id,
                author_id=consultant2.id
            ),
        ]
        
        db.session.add_all(replies)
        db.session.commit()
        print(f"✅ Created {len(replies)} forum replies")
        
        # Create sample blog posts
        posts = [
            Post(
                title='Top 5 Organic Farming Techniques for 2024',
                content='''Organic farming is becoming increasingly popular among farmers worldwide. Here are the top 5 techniques to maximize your yield while maintaining soil health:

1. **Crop Rotation**: Rotate your crops annually to maintain soil fertility and reduce pest buildup.
2. **Composting**: Create nutrient-rich compost to improve soil structure and provide organic matter.
3. **Companion Planting**: Use natural plant combinations to deter pests and improve growth.
4. **Mulching**: Apply organic mulch to retain moisture and suppress weeds naturally.
5. **Integrated Pest Management**: Use beneficial insects and organic pesticides instead of chemicals.

These methods have proven effective for thousands of farmers globally and can significantly improve your farm productivity.''',
                author_id=consultant1.id,
                category='Organic Farming',
                image_url='https://via.placeholder.com/400x300?text=Organic+Farming'
            ),
            Post(
                title='Understanding Soil pH and Its Impact on Crop Production',
                content='''Soil pH is one of the most important factors affecting crop production. Most crops thrive in slightly acidic to neutral soil (pH 6.0-7.5).

**Why pH matters:**
- Affects nutrient availability to plants
- Influences microbial activity in soil
- Impacts water retention capacity

**How to test soil pH:**
- Use a soil testing kit available at agricultural centers
- Send samples to laboratory for detailed analysis
- Simple home tests using vinegar or baking soda

**Adjusting soil pH:**
- To increase pH: Add lime to acidic soils
- To decrease pH: Add sulfur to alkaline soils

Regular soil testing ensures optimal growing conditions for your crops.''',
                author_id=consultant2.id,
                category='Soil Management',
                image_url='https://via.placeholder.com/400x300?text=Soil+Science'
            ),
            Post(
                title='Water Management in Agriculture: Conservation Techniques',
                content='''Water scarcity is becoming a critical issue in agriculture. Efficient water management can significantly reduce costs and improve sustainability.

**Modern irrigation techniques:**
- Drip irrigation: 60% more efficient than flood irrigation
- Sprinkler systems: Good for uniform water distribution
- Mulching: Reduces evaporation by 50%

**Water conservation tips:**
1. Monitor soil moisture regularly
2. Irrigate during cooler hours (early morning)
3. Use rainwater harvesting systems
4. Maintain irrigation equipment

Proper water management not only saves water but also improves crop quality and reduces operational costs.''',
                author_id=consultant1.id,
                category='Water Management',
                image_url='https://via.placeholder.com/400x300?text=Water+Management'
            ),
        ]
        
        db.session.add_all(posts)
        db.session.commit()
        print(f"✅ Created {len(posts)} blog posts")
        
        print("\n🎉 Database seeding completed successfully!")
        print(f"\nSummary:")
        print(f"  Users: {len(users)}")
        print(f"  Products: {len(products)}")
        print(f"  Consultants: {len(consultants)}")
        print(f"  Forum Posts: {len(forum_posts)}")
        print(f"  Forum Replies: {len(replies)}")
        print(f"  Blog Posts: {len(posts)}")
        print(f"\n📝 Test Account Credentials:")
        print(f"  Username: admin")
        print(f"  Password: admin123")

if __name__ == '__main__':
    seed_database()
