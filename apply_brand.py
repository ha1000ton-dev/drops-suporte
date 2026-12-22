#!/usr/bin/env python3
"""Aplica a marca Drops Suporte sobre o código do RustDesk.

Uso: python apply_brand.py <raiz do RustDesk> --source-url <URL pública deste repositório>

Cada troca confere quantas vezes o trecho aparece e aborta se o código original mudou:
é melhor falhar aqui do que publicar um executável com a marca pela metade.
"""
import argparse
import json
import pathlib
import re
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent


def edit(path, pairs):
    raw = path.read_bytes().decode("utf-8")
    crlf = "\r\n" in raw
    text = raw.replace("\r\n", "\n")
    for old, new, count in pairs:
        found = text.count(old)
        if found != count:
            sys.exit(f"ERRO: {path}: esperado {count}x, encontrado {found}x: {old[:70]!r}")
        text = text.replace(old, new)
    path.write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))
    print(f"[ok] {path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", type=pathlib.Path)
    ap.add_argument("--source-url", required=True)
    args = ap.parse_args()
    root, b = args.root, json.loads((HERE / "brand.json").read_text(encoding="utf-8"))
    # O nome vira serviço do Windows, pasta, processo e esquema de link (nome://): sem espaços.
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]{2,30}", b["app_name"]):
        sys.exit("ERRO: app_name deve ter só letras e números, sem espaços.")
    if not args.source_url.startswith("https://") or "'" in args.source_url:
        sys.exit("ERRO: --source-url inválida.")

    edit(root / "libs/hbb_common/src/config.rs", [
        ('RwLock::new("RustDesk".to_owned())', f'RwLock::new("{b["app_name"]}".to_owned())', 1),
        ('"rs-ny.rustdesk.com"', f'"{b["server"]}"', 1),
        ("OeVuKk5nlHiXp+APNn0Y3pC1Iwpwn44JGqrQCsWqmBw=", b["public_key"], 1),
        # Esconde "Parar serviço" no ícone da bandeja e nas Configurações: um clique ali remove o
        # serviço do Windows e o PC fica sem suporte remoto. "Iniciar serviço" continua visível.
        ("pub static ref BUILTIN_SETTINGS: RwLock<HashMap<String, String>> = Default::default();",
         "pub static ref BUILTIN_SETTINGS: RwLock<HashMap<String, String>> = RwLock::new(HashMap::from([\n"
         '        ("hide-stop-service".to_owned(), "Y".to_owned()),\n'
         "    ]));", 1),
    ])

    # Propriedades do executável. O copyright original é mantido (AGPL-3.0).
    edit(root / "flutter/windows/runner/Runner.rc", [
        ('"CompanyName", "Purslane Tech Pte. Ltd."', f'"CompanyName", "{b["company"]}"', 1),
        ('"FileDescription", "RustDesk Remote Desktop"', f'"FileDescription", "{b["description"]}"', 1),
        ('"ProductName", "RustDesk"', f'"ProductName", "{b["app_name"]}"', 1),
        ('"OriginalFilename", "rustdesk.exe"', f'"OriginalFilename", "{b["app_name"]}.exe"', 1),
        ('All rights reserved."', f'Modified by {b["company"]}. AGPL-3.0."', 1),
    ])
    for toml in ("Cargo.toml", "libs/portable/Cargo.toml"):
        edit(root / toml, [
            ('ProductName = "RustDesk"', f'ProductName = "{b["app_name"]}"', 1),
            ('FileDescription = "RustDesk Remote Desktop"', f'FileDescription = "{b["description"]}"', 1),
            ('OriginalFilename = "rustdesk.exe"', f'OriginalFilename = "{b["app_name"]}.exe"', 1),
        ])

    # Tela "Sobre": mantém autoria e licença do RustDesk e aponta para o código modificado.
    edit(root / "flutter/lib/desktop/pages/desktop_setting_page.dart", [
        ("""              InkWell(
                  onTap: () {
                    launchUrlString('https://rustdesk.com/privacy.html');
                  },
                  child: Text(
                    translate('Privacy Statement'),
                    style: linkStyle,
                  ).marginSymmetric(vertical: 4.0)),
""", "", 1),
        ("launchUrlString('https://rustdesk.com');", f"launchUrlString('{args.source_url}');", 1),
        ("translate('Website'),", "'Código-fonte (AGPL-3.0)',", 1),
        ("Purslane Tech Pte. Ltd.\\n$license'",
         f"Purslane Tech Pte. Ltd.\\n$license\\nBaseado no RustDesk, modificado por {b['company']}.'", 1),
    ])

    assets = HERE / "assets"
    for src, dst in (
        ("icon.ico", "res/icon.ico"),
        ("icon.ico", "res/tray-icon.ico"),
        ("icon.ico", "flutter/windows/runner/resources/app_icon.ico"),
        ("icon.ico", "flutter/assets/icon.ico"),
        ("icon.png", "res/icon.png"),
        ("icon.png", "flutter/assets/icon.png"),
        ("logo.png", "flutter/assets/logo.png"),
    ):
        shutil.copyfile(assets / src, root / dst)
        print(f"[ok] {dst}")


if __name__ == "__main__":
    main()
