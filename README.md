# CSO Weapon Roulette

카운터 스트라이크 온라인 랜덤무기 룰 이벤트 운영을 돕는 **비공식 팬 제작 Windows 데스크톱 앱**입니다. 게임 메모리, 패킷, 파일 또는 자동 조작에는 접근하지 않습니다.

## v0.1.0-alpha 구현 범위

- PySide6 기반 밀리터리 다크 테마 메인 윈도우와 10개 사이드바 메뉴
- 랜덤 무기 룰렛: 종류/등급 필터, 중복 방지, 추첨 기록 저장
- 무기 데이터 관리: 무기 추가 및 선택 삭제, JSON 저장, 룰렛 즉시 반영
- 참여자 관리: 닉네임 추가·삭제 및 JSON 저장
- 추첨 기록: SQLite 기록 조회 표
- 개발용 샘플 데이터 3종 (실제 게임 정보로 간주하지 않음)
- 무기 JSON 저장 및 SQLite 추첨 이력 저장
- Windows AppData 사용자 데이터 경로 사용
- 로컬 단독 운영 세션: 네트워크·서버·공유 기능 없이 현재 PC의 한 사용자 화면에만 결과 표시
- 기본 서비스 단위 테스트

## 실행

PowerShell에서 프로젝트 폴더 기준:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

테스트:

```powershell
python -m pytest
```

## Windows EXE 빌드

소스 코드를 수정한 뒤 아래 명령을 실행하면 최신 코드가 다시 패키징됩니다.

```powershell
.\scripts\build_exe.ps1
```

생성 위치는 `dist\CSOWeaponRoulette.exe`입니다. EXE는 자동으로 소스 변경을 감지하지 않으므로, 코드를 수정할 때마다 위 빌드 명령을 다시 실행해야 합니다. 이 과정을 고정하기 위해 빌드 진입점과 옵션을 [scripts/build_exe.ps1](./scripts/build_exe.ps1)에 한 곳으로 모았습니다.

사용자 데이터는 `%APPDATA%\CSO Weapon Roulette`에 저장됩니다. 현재 버전의 샘플 무기 정보는 개발 검증용이며 실제 무기명/등급을 임의로 확정하지 않습니다.

## 코드별 역할과 수정 영향

| 파일 | 역할 | 이 파일을 수정하면 영향을 받는 기능 |
|---|---|---|
| `main.py` | QApplication을 만들고 메인 윈도우를 실행하는 진입점 | 앱 시작 방식, 전역 앱 설정 |
| `models/weapon.py` | 무기 데이터 구조와 JSON 변환 담당 | 무기 필드, JSON 호환성, 룰렛 입력 |
| `services/data_store.py` | AppData 경로, 무기/참여자 JSON, 추첨 SQLite 저장 담당 | 모든 데이터 저장·복원, 기존 사용자 데이터 호환성 |
| `services/roulette_service.py` | 필터, 제외, 중복 방지, 일반/가중치 추첨 담당 | 추첨 공정성 및 결과 규칙 |
| `ui/main_window.py` | 사이드바와 화면 순서, 공통 스타일 담당 | 메뉴 순서, 화면 연결, 전체 테마 |
| `ui/roulette.py` | 추첨 조건 입력과 결과 표시 담당 | 룰렛 화면 동작, 서비스 호출 방식 |
| `ui/weapon_manager.py` | 무기 추가·삭제 화면 담당 | 무기 JSON 내용과 룰렛 데이터 갱신 |
| `ui/participant_manager.py` | 참여자 등록·삭제 화면 담당 | 참여자 JSON 내용 |
| `ui/history.py` | SQLite 추첨 기록 조회 담당 | 기록 표의 표시 컬럼 |
| `tests/test_roulette.py` | 추첨 핵심 규칙 자동 검증 | 기능 변경 시 회귀 테스트 기준 |

### 수정할 때의 기준

1. **추첨 규칙 변경**: UI가 아니라 `services/roulette_service.py`를 먼저 수정하고 테스트를 추가합니다.
2. **무기 필드 추가**: `models/weapon.py` → `services/data_store.py` → 관리 화면 순서로 수정합니다.
3. **저장 방식 변경**: 기존 JSON/SQLite 사용자 데이터가 있으므로 마이그레이션 또는 백업을 먼저 설계합니다.
4. **메뉴 추가**: `ui/main_window.py`의 `menu` 목록과 `_add_pages()`를 같은 순서로 함께 수정합니다.
5. **색상·레이아웃 변경**: `ui/main_window.py`의 `_stylesheet()`가 공통 스타일 진입점입니다.

각 주요 모듈의 파일 상단에도 수정 영향 범위를 한글 주석으로 기록해 두었습니다.

## 다음 단계

이벤트 관리 CRUD, 가중치·제외 UI, 이미지 미리보기, 백업/복원, 기록 내보내기, PyInstaller 빌드 스크립트와 통합 테스트를 추가합니다.

