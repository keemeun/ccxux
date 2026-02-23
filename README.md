# 더미 데이터 채우기 피그마 플러그인

작업 효율화를 위한 더미 데이터 자동 채우기 플러그인입니다.

## 📚 문서 안내

이 프로젝트에는 비개발자를 위한 상세한 가이드가 포함되어 있습니다:

1. **🚀 빠른시작.md** - 가장 빠르게 시작하기 (1분 안에!)
2. **📖 설치가이드.md** - 단계별 상세 설치 가이드
3. **💻 개발가이드.md** - 플러그인 개발 방법 및 API 사용법

## ⚡ 빠른 시작

### 필수 준비물
- **Figma 데스크톱 앱** (웹 버전 불가): https://www.figma.com/downloads/
- **Node.js** (LTS 버전 권장): https://nodejs.org/en/download/

### 설치 단계

1. **Node.js 설치 확인**
   ```bash
   node --version
   npm --version
   ```

2. **프로젝트 의존성 설치**
   ```bash
   npm install
   ```

3. **코드 컴파일**
   ```bash
   npm run build
   ```

4. **개발 모드 실행** (코드 수정 시 자동 반영)
   ```bash
   npm run watch
   ```

### 피그마에서 플러그인 실행

1. Figma 데스크톱 앱 실행
2. 아무 파일이나 열기
3. `Plugins` > `Development` > `Import plugin from manifest...`
4. `manifest.json` 파일 선택
5. `Plugins` > `Development` > `dummy` 실행

## 📁 프로젝트 구조

```
dummy/
├── code.ts          # 플러그인 메인 로직 (TypeScript)
├── code.js          # 컴파일된 JavaScript (자동 생성)
├── ui.html          # 플러그인 UI 화면
├── manifest.json    # 플러그인 설정 및 권한
├── package.json     # 프로젝트 의존성 관리
├── tsconfig.json    # TypeScript 컴파일 설정
├── 빠른시작.md      # 빠른 시작 가이드
├── 설치가이드.md    # 상세 설치 가이드
└── 개발가이드.md    # 개발 가이드
```

## 🛠️ 개발 명령어

- `npm install` - 필요한 패키지 설치
- `npm run build` - TypeScript를 JavaScript로 컴파일
- `npm run watch` - 개발 모드 (파일 변경 시 자동 컴파일)
- `npm run lint` - 코드 검사
- `npm run lint:fix` - 코드 검사 및 자동 수정

## 📖 참고 자료

- **공식 문서**: https://www.figma.com/plugin-docs/
- **플러그인 API**: https://www.figma.com/plugin-docs/api/api-reference/
- **한국어 튜토리얼**: https://velog.io/@baesh/초간단-피그마-번역-플러그인-만들기

## 💡 이 플러그인으로 할 수 있는 것

- 선택한 텍스트에 더미 데이터 자동 채우기
- 프레임 내 모든 텍스트에 일괄 더미 데이터 적용
- 이름, 이메일, 회사명 등 다양한 더미 데이터 제공

## ⚠️ 주의사항

- **반드시 Figma 데스크톱 앱을 사용해야 합니다** (웹 버전에서는 개발 불가)
- 코드를 수정한 후에는 `npm run build` 또는 `npm run watch`를 실행해야 합니다
- `code.ts`를 수정하면 자동으로 `code.js`가 생성됩니다

## 🆘 문제 해결

자세한 문제 해결 방법은 `설치가이드.md`의 "문제 해결" 섹션을 참고하세요.

---

**더 자세한 정보가 필요하신가요?**
- 설치 방법: `설치가이드.md` 참고
- 개발 방법: `개발가이드.md` 참고
- 빠른 시작: `빠른시작.md` 참고
