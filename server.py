import http.server
import socketserver
import webbrowser
import threading

PORT = 8000
Handler = http.server.SimpleHTTPRequestHandler

def abrir_navegador():
    webbrowser.open(f"http://localhost:{PORT}")

if __name__ == "__main__":
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print("====================================================")
        print(" 🧁 SERVIDOR ATIVADO (MINIMALISMO E DESIGN REAL) 🧁 ")
        print("====================================================")
        print(f"👉 Rodando localmente em: http://localhost:{PORT}")
        print("👋 Para desligar o servidor, pressione: Ctrl + C")
        print("====================================================")
        
        threading.Thread(target=abrir_navegador).start()
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor encerrado.")