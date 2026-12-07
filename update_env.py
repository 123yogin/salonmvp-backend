import os

env_path = '.env'
key = 'DATABASE_URL'
value = os.environ.get('NEON_DATABASE_URL')  # set it in your shell; never commit the real URL
if not value:
    raise SystemExit('Set NEON_DATABASE_URL first (postgresql://USER:PASSWORD@HOST/DB?sslmode=require)')

lines = []
if os.path.exists(env_path):
    with open(env_path, 'r') as f:
        lines = f.readlines()

# Remove existing DATABASE_URL if any
lines = [l for l in lines if not l.startswith(f'{key}=')]

# Add new key
if lines and not lines[-1].endswith('\n'):
    lines[-1] += '\n'
lines.append(f'{key}={value}\n')

with open(env_path, 'w') as f:
    f.writelines(lines)

print("Updated .env with the database URL from NEON_DATABASE_URL")
