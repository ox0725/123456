```html
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>웹툰 추천 프로그램</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f5f3ff;
            text-align: center;
            margin: 0;
            padding: 40px;
        }

        .container {
            max-width: 600px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        }

        h1 {
            color: #6c4cff;
        }

        select, button {
            padding: 12px;
            margin: 10px;
            border-radius: 10px;
            border: 1px solid #ccc;
            font-size: 16px;
        }

        button {
            background-color: #6c4cff;
            color: white;
            border: none;
            cursor: pointer;
        }

        button:hover {
            background-color: #5235d4;
        }

        #result {
            margin-top: 25px;
            padding: 20px;
            background-color: #f0edff;
            border-radius: 15px;
            display: none;
        }

        .webtoon {
            margin: 15px 0;
            padding: 15px;
            background-color: white;
            border-radius: 12px;
        }

        .webtoon h3 {
            color: #6c4cff;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>📚 웹툰 추천 프로그램</h1>

    <p>좋아하는 웹툰 장르를 선택해보세요!</p>

    <select id="genre">
        <option value="">장르를 선택하세요</option>
        <option value="romance">로맨스 💕</option>
        <option value="action">액션 ⚔️</option>
        <option value="fantasy">판타지 🔮</option>
        <option value="comedy">개그 😂</option>
        <option value="thriller">스릴러 👻</option>
    </select>

    <br>

    <button onclick="recommendWebtoon()">웹툰 추천받기!</button>

    <div id="result">
        <h2>✨ 추천 웹툰</h2>
        <div id="webtoonList"></div>
    </div>

</div>

<script>

    const webtoons = {

        romance: [
            {
                title: "여신강림",
                description: "화장과 외모를 둘러싼 청춘들의 로맨스 이야기"
            },
            {
                title: "이번 생도 잘 부탁해",
                description: "전생을 기억하는 주인공의 특별한 로맨스"
            },
            {
                title: "바른연애 길잡이",
                description: "대학생들의 풋풋한 사랑 이야기"
            }
        ],

        action: [
            {
                title: "외모지상주의",
                description: "새로운 몸을 갖게 된 주인공의 학교생활과 성장 이야기"
            },
            {
                title: "싸움독학",
                description: "싸움을 배우며 성장하는 주인공의 이야기"
            },
            {
                title: "나 혼자만 레벨업",
                description: "최약체 헌터가 강력한 존재로 성장하는 이야기"
            }
        ],

        fantasy: [
            {
                title: "전지적 독자 시점",
                description: "소설 속 세계가 현실이 되면서 벌어지는 이야기"
            },
            {
                title: "신의 탑",
                description: "탑을 오르며 다양한 사람들과 만나는 판타지 이야기"
            },
            {
                title: "마루한 - 구현동화전",
                description: "무협과 판타지가 결합된 흥미로운 이야기"
            }
        ],

        comedy: [
            {
                title: "마음의 소리",
                description: "일상에서 벌어지는 재미있는 에피소드"
            },
            {
                title: "놓지마 정신줄",
                description: "정신줄을 놓을 것 같은 재미있는 가족 이야기"
            },
            {
                title: "유미의 세포들",
                description: "주인공의 머릿속 세포들이 펼치는 재미있는 이야기"
            }
        ],

        thriller: [
            {
                title: "타인은 지옥이다",
                description: "낯선 고시원에서 벌어지는 섬뜩한 이야기"
            },
            {
                title: "돼지우리",
                description: "섬에 고립된 주인공에게 벌어지는 미스터리"
            },
            {
                title: "기기괴괴",
                description: "기묘하고 무서운 사건들을 다루는 옴니버스 이야기"
            }
        ]
    };


    function recommendWebtoon() {

        const genre = document.getElementById("genre").value;
        const result = document.getElementById("result");
        const list = document.getElementById("webtoonList");

        if (genre === "") {
            alert("장르를 먼저 선택해주세요!");
            return;
        }

        list.innerHTML = "";

        const recommendations = webtoons[genre];

        recommendations.forEach(function(webtoon) {

            const div = document.createElement("div");

            div.className = "webtoon";

            div.innerHTML = `
                <h3>📖 ${webtoon.title}</h3>
                <p>${webtoon.description}</p>
            `;

            list.appendChild(div);
        });

        result.style.display = "block";
    }

</script>

</body>
</html>
```
