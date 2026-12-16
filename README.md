# CSO Weapon Roulette

카운터 스트라이크 온라인 랜덤무기 룰 이벤트 운영을 돕는 **비공식 팬 제작 Windows 데스크톱 앱**입니다. 게임 메모리, 패킷, 파일 또는 자동 조작에는 접근하지 않습니다.

## v0.1.0-alpha 구현 범위

- PySide6 기반 밀리터리 다크 테마 메인 윈도우와 10개 사이드바 메뉴
- 랜덤 무기 룰렛: 종류/등급 필터, 중복 방지, 제외 가능한 서비스 구조, 추첨 기록 저장
- 개발용 샘플 데이터 3종 (실제 게임 정보로 간주하지 않음)
- 무기 JSON 저장 및 SQLite 추첨 이력 저장
- Windows AppData 사용자 데이터 경로 사용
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

사용자 데이터는 `%APPDATA%\CSO Weapon Roulette`에 저장됩니다. 현재 버전의 샘플 무기 정보는 개발 검증용이며 실제 무기명/등급을 임의로 확정하지 않습니다.

## 다음 단계

이벤트/참여자/무기 데이터 관리 CRUD, 가중치·제외 UI, 이미지 미리보기, 백업/복원, 기록 내보내기, PyInstaller 빌드 스크립트와 통합 테스트를 추가합니다.

