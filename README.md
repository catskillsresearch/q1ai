# q1ai
2025 Q1 Metaculus AI Benchmarking Challenge

openssl aes-256-cbc -salt -in tokens.yaml -out tokens.yaml.openssl -pass pass:your_password

Replace "your_password" with your chosen password

To decrypt the file later, you can use:

openssl aes-256-cbc -d -in tokens.yaml.openssl -out recovered_tokens.yaml
