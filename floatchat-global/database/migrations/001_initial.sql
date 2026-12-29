CREATE TABLE conversations (id uuid PRIMARY KEY, created_at timestamptz NOT NULL DEFAULT now(), title text);
CREATE TABLE messages (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, conversation_id uuid NOT NULL REFERENCES conversations(id) ON DELETE CASCADE, role text NOT NULL CHECK (role IN ('user','assistant','system')), content text NOT NULL, created_at timestamptz NOT NULL DEFAULT now());
CREATE INDEX messages_conversation_idx ON messages(conversation_id,id);
