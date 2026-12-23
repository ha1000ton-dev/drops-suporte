# Drops Suporte (Android)

Aplicativo `com.dropstecnologia.suporte.limitada` 1.5.5.1: o RustDesk 1.5.5 (commit
`c8fcee54fa301850cbe22190e0c2dc38ba4f67bf`) com a marca e o servidor da Drops Tecnologia.
Licença [AGPL-3.0](../LICENSE), a mesma do RustDesk.

O código-fonte completo, já modificado, está na release
[`android-1.5.5.1-1`](https://github.com/ha1000ton-dev/drops-suporte/releases/tag/android-1.5.5.1-1).
[`drops.patch`](drops.patch) mostra as alterações de texto em relação ao original.

## O que muda

- Nome, ícones, `applicationId`, servidor e chave pública padrão.
- Somente visualização: sem o serviço de acessibilidade, o técnico vê a tela, mas não toca nela. A versão anterior, com
  controle por toque, está na release [`android-1.5.5-1`](https://github.com/ha1000ton-dev/drops-suporte/releases/tag/android-1.5.5-1).
- Sem início automático, janela flutuante, isenção de bateria e câmera (permissões removidas).
- Bibliotecas nativas comprimidas no APK e `flutter/assets/scam.png` reduzida, para diminuir o tamanho.

## Compilar

Em Ubuntu 22.04 ou mais novo, com as versões definidas em `.github/workflows/flutter-build.yml` do próprio código
(Flutter, Rust, NDK, `cargo-ndk`, `flutter_rust_bridge_codegen`, vcpkg), na pasta do código:

```bash
export ANDROID_NDK_HOME=... VCPKG_ROOT=...
export CARGO_PROFILE_RELEASE_OPT_LEVEL=s
SYSROOT="$ANDROID_NDK_HOME/toolchains/llvm/prebuilt/linux-x86_64/sysroot"
export BINDGEN_EXTRA_CLANG_ARGS_aarch64_linux_android="--sysroot=$SYSROOT -isystem $SYSROOT/usr/include/aarch64-linux-android"

(cd flutter && flutter pub get)
flutter_rust_bridge_codegen --rust-input ./src/flutter_ffi.rs \
  --dart-output ./flutter/lib/generated_bridge.dart --c-output ./flutter/macos/Runner/bridge_generated.h
bash ./flutter/build_android_deps.sh arm64-v8a
bash ./flutter/ndk_arm64.sh

JNI=flutter/android/app/src/main/jniLibs/arm64-v8a; mkdir -p "$JNI"
cp target/aarch64-linux-android/release/liblibrustdesk.so "$JNI/librustdesk.so"
cp "$SYSROOT/usr/lib/aarch64-linux-android/libc++_shared.so" "$JNI/"
(cd flutter && flutter build apk --release --target-platform android-arm64 --split-per-abi \
  --build-name=1.5.5.1 --build-number=74)
```

O APK sai assinado com a chave de depuração; assine com a sua própria chave usando `apksigner`.
