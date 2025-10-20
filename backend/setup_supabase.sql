-- TigerRizz Database Setup for Supabase
-- Run this SQL in your Supabase dashboard -> SQL Editor

-- Drop tables if they exist (for clean setup)
DROP TABLE IF EXISTS swipes CASCADE;
DROP TABLE IF EXISTS users CASCADE;

-- Create users table
CREATE TABLE users (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    bio TEXT,
    photos JSONB DEFAULT '[]'::jsonb,
    location TEXT,
    interests JSONB DEFAULT '[]'::jsonb,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    is_active BOOLEAN DEFAULT true
);

-- Create swipes table
CREATE TABLE swipes (
    user_id TEXT NOT NULL,
    target_user_id TEXT NOT NULL,
    is_like BOOLEAN NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    PRIMARY KEY (user_id, target_user_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (target_user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Create indexes for better performance
CREATE INDEX idx_users_active ON users(is_active);
CREATE INDEX idx_users_age ON users(age);
CREATE INDEX idx_users_location ON users(location);
CREATE INDEX idx_swipes_user_id ON swipes(user_id);
CREATE INDEX idx_swipes_target_user_id ON swipes(target_user_id);
CREATE INDEX idx_swipes_created_at ON swipes(created_at);

-- Enable Row Level Security (RLS)
ALTER TABLE users ENABLE ROW LEVEL SECURITY;
ALTER TABLE swipes ENABLE ROW LEVEL SECURITY;

-- Create policies for public access (we'll secure this later with auth)
CREATE POLICY "Allow all operations on users" ON users FOR ALL USING (true) WITH CHECK (true);
CREATE POLICY "Allow all operations on swipes" ON swipes FOR ALL USING (true) WITH CHECK (true);

-- Create function to automatically update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Create trigger to automatically update updated_at
CREATE TRIGGER update_users_updated_at 
    BEFORE UPDATE ON users 
    FOR EACH ROW 
    EXECUTE FUNCTION update_updated_at_column();

-- Insert some sample data for testing
INSERT INTO users (id, name, age, bio, photos, location, interests) VALUES
('1', 'Alex', 24, '🎨 Artist | 🏃 Runner | Coffee enthusiast', '["https://picsum.photos/400/600?random=1"]', 'New York, NY', '["Art", "Running", "Coffee"]'),
('2', 'Sam', 26, '🎸 Musician | 🌮 Foodie | Dog lover 🐕', '["https://picsum.photos/400/600?random=2"]', 'Brooklyn, NY', '["Music", "Food", "Dogs"]'),
('3', 'Jordan', 23, '📚 Bookworm | 🏔️ Hiking | Netflix binger', '["https://picsum.photos/400/600?random=3"]', 'Manhattan, NY', '["Reading", "Hiking", "Movies"]'),
('4', 'Taylor', 25, '💻 Developer | 🎮 Gamer | Pizza connoisseur', '["https://picsum.photos/400/600?random=4"]', 'Queens, NY', '["Coding", "Gaming", "Pizza"]'),
('5', 'Casey', 27, '✈️ Travel addict | 📸 Photography | Yoga enthusiast', '["https://picsum.photos/400/600?random=5"]', 'Manhattan, NY', '["Travel", "Photography", "Yoga"]'),
('6', 'Morgan', 22, '🎵 DJ | 🌙 Night owl | Fitness junkie', '["https://picsum.photos/400/600?random=6"]', 'Brooklyn, NY', '["Music", "Fitness", "Nightlife"]'),
('7', 'Riley', 28, '🍳 Chef | 🍷 Wine lover | Cat parent 🐱', '["https://picsum.photos/400/600?random=7"]', 'Manhattan, NY', '["Cooking", "Wine", "Cats"]'),
('8', 'Avery', 24, '🏄‍♀️ Surfer | 🌱 Vegan | Beach bum', '["https://picsum.photos/400/600?random=8"]', 'Queens, NY', '["Surfing", "Vegan", "Beach"]');

-- Success message
SELECT 'TigerRizz database setup completed successfully! 🐯' as message;

