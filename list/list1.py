"""리스트와 딕셔너리로 도시 데이터를 다루는 예제.

원본은 스크립트 최상단에서 바로 실행되는 형태였다. 재사용과 테스트를
위해 데이터 구성과 출력을 함수로 분리했다.
"""

REGIONS = ["서울", "경기", "인천", "부산"]
POPULATIONS = ["950만명", "1350만명", "290만명", "340만명"]
FAMOUS_SPOTS = ["남산타워", "수원화성", "월미도", "해운대"]
SPECIALTIES = ["한강", "국제공항", "항구", "광안대교"]


def build_city_data(regions, populations):
    """도시권별 묶음 데이터를 구성한다.

    각 항목은 ``[권역명, [지역리스트, 인구리스트], 특징]`` 형태다.
    """
    return [
        ["수도권", [regions[0:3], populations[0:3]], "대한민국 중심지"],
        ["영남권", [[regions[3]], [populations[3]]], "제2경제도시"],
        ["전체도시", [regions, populations], "주요 도시권"],
    ]


def build_local_details(regions, famous_spots, specialties):
    """도시별 (명소, 특징) 매핑을 딕셔너리로 만든다."""
    return {
        region: [spot, feature]
        for region, spot, feature in zip(regions, famous_spots, specialties)
    }


def format_area_block(area):
    """하나의 권역 블록을 출력용 문자열로 만든다."""
    name, data, feature = area
    lines = [f"\n{name} 정보:"]
    if isinstance(data[0], list):
        for city, pop in zip(data[0], data[1]):
            lines.append(f"- {city}: {pop}")
    lines.append(f"- 특징: {feature}")
    lines.append("-" * 30)
    return "\n".join(lines)


def format_local_details(details):
    """도시별 상세 정보를 출력용 문자열로 만든다."""
    lines = ["\n각 도시 상세 정보:"]
    for city, detail in details.items():
        lines.append(f"\n{city}:")
        lines.append(f"- 명소: {detail[0]}")
        lines.append(f"- 특징: {detail[1]}")
    return "\n".join(lines)


if __name__ == "__main__":
    city_data = build_city_data(REGIONS, POPULATIONS)
    for area in city_data:
        print(format_area_block(area))

    local_details = build_local_details(REGIONS, FAMOUS_SPOTS, SPECIALTIES)
    print(format_local_details(local_details))
