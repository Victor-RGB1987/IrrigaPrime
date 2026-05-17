const express = require('express');

const app = express();
const port = 3000;

// Permitir JSON
app.use(express.json());

// Rota para receber dados
app.post('/dados', (req, res) => {

    const dados = req.body;

    console.log('Dados recebidos:', dados);

    res.status(200).send('Dados recebidos com sucesso!');
});

// Rota teste
app.get('/', (req, res) => {
    res.send('Servidor online!');
});

// Iniciar servidor
app.listen(port, () => {
    console.log(`Servidor rodando na porta ${port}`);
});