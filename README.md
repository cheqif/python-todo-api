cat > README.md << 'EOF'
# Python Todo API 🚀

生产级 FastAPI + SQLite + Docker Todo 应用

## 快速开始

```bash
git clone https://github.com/你的用户名/python-todo-api.git
cd python-todo-api
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
