import time
import random
import json
from datetime import datetime

def simular_sensor_coleira(pet_id):
    """Simula a captura de dados de um Edge Device (Coleira IoT) a cada ciclo."""
    #simular conceiras
    nivel_coceira = random.choices([random.randint(0, 3), random.randint(7, 10)], weights=[85, 15])[0]
    nivel_atividade = random.randint(1, 10)
    
    payload = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "pet_id": pet_id,
        "telemetria": {
            "frequencia_coceira": nivel_coceira, #0 a 10
            "atividade_motora": nivel_atividade  #0 a 10
        }
    }
    return payload

def motor_analise_ia(dados_iot):
    coceira = dados_iot["telemetria"]["frequencia_coceira"]
    
    if coceira >= 7:
        return {
            "status": "ALERTA",
            "diagnostico_previo": "Possível Dermatite ou Ectoparasitas (Pulgas/Carrapatos)",
            "gatilho_iob": "Notificação Push: 'Notamos que o Thor está se coçando muito hoje. Que tal agendar um check-up dermatológico com 15% de desconto agora?'"
        }
    return {"status": "NORMAL"}

if __name__ == "__main__":
    print("=== INICIANDO SERVIÇO DE TELEMETRIA IoT (PetHealth ) ===")
    print("[INFO] Aguardando conexão com o Edge Device (Coleira inteligente)...\n")
    time.sleep(2)
    
    pet_alvo = "ID-679-THOR"
    ciclos = 1
    
    try:
        #loop simulando o stream de dados da coleira
        while True:
            dados_atuais = simular_sensor_coleira(pet_alvo)
            print(f"[IoT] Dados Recebidos: {json.dumps(dados_atuais)}")
            
            analise = motor_analise_ia(dados_atuais)
            
            if analise["status"] == "ALERTA":
                print("\n" + "="*60)
                print("🚨 ANOMALIA DETECTADA PELO MOTOR DE IA 🚨")
                print(f"-> Diagnóstico: {analise['diagnostico_previo']}")
                print(f"-> Ação IoB Disparada: {analise['gatilho_iob']}")
                print("="*60 + "\n")
                
                time.sleep(4) 
            
            time.sleep(1.5)
            ciclos += 1
            
    except KeyboardInterrupt:
        print("\n[INFO] Simulação encerrada pelo usuário.")