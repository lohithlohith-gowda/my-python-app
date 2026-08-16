# 2-Tier Web Application Using Docker

An isolated, multi-container web application architecture featuring a Python Flask frontend/backend service tightly coupled with a PostgreSQL database state container.

## 🏗️ Architecture Design
- **Tier 1 (Application Layer)**: Python 3.11 web runtime parsing requests via Flask framework.
- **Tier 2 (Data Layer)**: PostgreSQL 15 secure relational database managing persistent storage.
- **Orchestration**: Managed via isolated virtual networking layers via Docker Compose.

## 🚀 Installation & Deployment
1. Ensure **Docker Desktop** is open and active on the host machine.
2. Clone or open this project directory within your Windows PowerShell terminal.
3. Instantiate and compile both application layers utilizing a clean build instruction:
   ```bash
   docker compose down; docker compose up --build
   ```
4. Access the operating system deployment endpoint via web browser:
   ```text
   http://localhost:5000
   ```

## 🔒 Default Verification Credentials
- **Username**: admin
- **Password**: password123