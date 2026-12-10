# DropsSuporte (Windows)

Cliente de acesso remoto da **Drops Tecnologia** para Windows: o [RustDesk](https://github.com/rustdesk/rustdesk)
com o nome, o ícone e o servidor da Drops. Projeto independente, **não** afiliado nem endossado pela equipe do RustDesk.

## O que muda em relação ao RustDesk

Tudo está em [`apply_brand.py`](apply_brand.py) e [`brand.json`](brand.json): nome, ícones, propriedades do
executável, servidor e chave pública padrão, e a tela "Sobre". O funcionamento do programa não é alterado.

## Código-fonte

A versão exata do RustDesk usada está em `UPSTREAM_COMMIT`, no arquivo
[`build.yml`](.github/workflows/build.yml). Cada release traz também o código-fonte completo, já modificado.

## Compilar

Aba **Actions → Compilar DropsSuporte → Run workflow**. O resultado sai em **Releases**.

## Licença

[AGPL-3.0](LICENSE), a mesma do RustDesk. Copyright © Purslane Tech Pte. Ltd. e colaboradores do RustDesk;
modificações © Drops Tecnologia.
