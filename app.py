from flask import Flask
from flask_restx import Api, Resource, fields


app = Flask(__name__)
api = Api(app, version='1.0', title='My first FlaskAPI', description='My first FlaskAPI haha')


model = api.model('Model', {'text': fields.String(required=True, description='Text field', nullable=False, default='Hello World!')})
@api.route('/hello')
class HelloWorld(Resource):
    def get(self):
        return {'message': 'get Hello World!'}
    def post(self):
        return {'message': 'post Hello World!'}
    def pu(self):
        return {'message': 'put Hello World!'}
    def delete(self):
        return {'message': 'delete Hello World!'}
    def options(self):
        return {'message': 'options Hello World!'}
@api.route('/')
class Instruct(Resource):
    @api.expect(model)
    def post(self):
        user_input = api.payload['text']
        model_name = api.payload.get('model_name', '히히 잼민이')
        return user_input, 200

# 서버 실행

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)