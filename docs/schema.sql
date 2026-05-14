CREATE TABLE jobs (
    id VARCHAR PRIMARY KEY,
    url VARCHAR NOT NULL,
    goal TEXT NOT NULL,
    status VARCHAR,
    logs TEXT,
    result TEXT,
    error TEXT,
    screenshot TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);