import json
import sys

JSON_FILE = "Json.txt"
N_ID = 91580984  # n_id fixo, sempre o mesmo para todos os blocos


def ler_jsons(caminho):
    with open(caminho, "r", encoding="utf-8") as f:
        texto = f.read()

    decoder = json.JSONDecoder()
    objetos = []
    pos = 0
    tamanho = len(texto)

    while pos < tamanho:
        while pos < tamanho and texto[pos] in " \t\r\n":
            pos += 1
        if pos >= tamanho:
            break
        obj, fim = decoder.raw_decode(texto, pos)
        objetos.append(obj)
        pos = fim

    return objetos


def montar_clob(obj):
    texto_json = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return texto_json.replace("'", "''")


def montar_bloco(indice, total, obj):
    identificacao = str(obj.get("identificacaoCarga", "")).replace("'", "''")
    clob = montar_clob(obj)
    largura = len(str(total))
    rotulo = str(indice).zfill(largura)

    return f"""SET SERVEROUTPUT ON;

DECLARE
    v_json  CLOB := '{clob}';
    v_status NUMBER;
    v_info   VARCHAR2(4000);
BEGIN
  DBMS_OUTPUT.PUT_LINE('[{rotulo}] = {identificacao}');
  UPDATE sfw_gov_transferencia SET cl_mensagem_envio = v_json, cl_mensagem_resposta = NULL, n_status_transferencia = 1, s_info_processamento = NULL WHERE n_id = {N_ID};
  COMMIT;
  LOOP
    SELECT n_status_transferencia, s_info_processamento INTO v_status, v_info FROM sfw_gov_transferencia WHERE n_id = {N_ID};
    IF v_info IS NOT NULL THEN
      DBMS_OUTPUT.PUT_LINE('Status: ' || v_status || ' | Info: ' || v_info);
      EXIT;
    END IF;
    DBMS_LOCK.SLEEP(2);
  END LOOP;
END;
/
"""


def main():
    objetos = ler_jsons(JSON_FILE)
    total = len(objetos)
    blocos = [montar_bloco(i + 1, total, obj) for i, obj in enumerate(objetos)]
    saida = "\n".join(blocos)

    print(saida)

    with open("ScriptGerado.sql", "w", encoding="utf-8") as f:
        f.write(saida)


if __name__ == "__main__":
    main()
