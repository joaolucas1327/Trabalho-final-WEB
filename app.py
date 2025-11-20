from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from config import config
from models import db, Todo
import os

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Debug: mostra qual banco está sendo usado
    print(f"📁 Usando banco: {app.config['SQLALCHEMY_DATABASE_URI']}")
    
    # Inicializar o banco de dados
    db.init_app(app)
    
    # Criar as tabelas
    with app.app_context():
        db.create_all()
        print("✅ Tabelas criadas/verificadas")
    
    # Rota principal - serve o HTML
    @app.route('/')
    def index():
        return render_template('index.html')
    
    # 🔥 ROTAS DA API - compatíveis com seu frontend
    
    # GET /api/tasks - Listar todas as tarefas
    @app.route('/api/tasks', methods=['GET'])
    def get_tasks():
        try:
            todo_list = Todo.query.all()
            tasks = []
            for todo in todo_list:
                tasks.append({
                    'id': todo.id,
                    'title': todo.title,
                    'done': todo.complete  # Seu frontend espera 'done', mas no model é 'complete'
                })
            return jsonify(tasks)
        except Exception as e:
            print(f"❌ Erro ao buscar tarefas: {e}")
            return jsonify({'error': 'Erro ao buscar tarefas'}), 500
    
    # POST /api/tasks - Criar nova tarefa
    @app.route('/api/tasks', methods=['POST'])
    def create_task():
        try:
            data = request.get_json()
            title = data.get('title')
            
            if title and title.strip():
                new_todo = Todo(title=title.strip(), complete=False)
                db.session.add(new_todo)
                db.session.commit()
                print(f"✅ Todo adicionado: {title}")
                return jsonify({'message': 'Tarefa criada com sucesso'}), 201
            else:
                return jsonify({'error': 'Título é obrigatório'}), 400
        except Exception as e:
            print(f"❌ Erro ao criar tarefa: {e}")
            return jsonify({'error': 'Erro ao criar tarefa'}), 500
    
    # PUT /api/tasks/<id> - Atualizar tarefa (marcar como feita/não feita)
    @app.route('/api/tasks/<int:task_id>', methods=['PUT'])
    def update_task(task_id):
        try:
            data = request.get_json()
            done = data.get('done')
            
            todo = Todo.query.get(task_id)
            if todo:
                todo.complete = done  # Seu frontend envia 'done', mas no model é 'complete'
                db.session.commit()
                print(f"✅ Todo atualizado: {todo.title} -> {todo.complete}")
                return jsonify({'message': 'Tarefa atualizada com sucesso'})
            else:
                return jsonify({'error': 'Tarefa não encontrada'}), 404
        except Exception as e:
            print(f"❌ Erro ao atualizar tarefa: {e}")
            return jsonify({'error': 'Erro ao atualizar tarefa'}), 500
    
    # DELETE /api/tasks/<id> - Excluir tarefa
    @app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
    def delete_task(task_id):
        try:
            todo = Todo.query.get(task_id)
            if todo:
                db.session.delete(todo)
                db.session.commit()
                print(f"✅ Todo removido: {todo.title}")
                return jsonify({'message': 'Tarefa excluída com sucesso'})
            else:
                return jsonify({'error': 'Tarefa não encontrada'}), 404
        except Exception as e:
            print(f"❌ Erro ao excluir tarefa: {e}")
            return jsonify({'error': 'Erro ao excluir tarefa'}), 500
    
    # 🔄 ROTAS LEGADO (opcional) - para compatibilidade se você tiver outros links
    @app.route('/add', methods=['POST'])
    def add_legacy():
        title = request.form.get('title')
        if title and title.strip():
            new_todo = Todo(title=title.strip(), complete=False)
            db.session.add(new_todo)
            db.session.commit()
        return redirect(url_for('index'))
    
    @app.route('/update/<int:todo_id>')
    def update_legacy(todo_id):
        todo = Todo.query.get(todo_id)
        if todo:
            todo.complete = not todo.complete
            db.session.commit()
        return redirect(url_for('index'))
    
    @app.route('/delete/<int:todo_id>')
    def delete_legacy(todo_id):
        todo = Todo.query.get(todo_id)
        if todo:
            db.session.delete(todo)
            db.session.commit()
        return redirect(url_for('index'))
    
    return app

if __name__ == '__main__':
    app = create_app('development')
    app.run(debug=True)