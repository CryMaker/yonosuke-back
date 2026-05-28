"""
种子数据脚本：往数据库写入开发/测试用的示例数据。

运行方式：.venv/Scripts/python -m app.seed
已有数据时自动跳过，不会重复插入。
"""
from datetime import datetime
from sqlalchemy.orm import Session
from app.database import engine, SessionLocal, Base
from app.models.author import Author
from app.models.article import Article
from app.models.excerpt import LiteraryExcerpt


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    # 如果已有数据则跳过，避免重复插入
    if db.query(Author).count() > 0:
        print("Database already seeded. Skipping.")
        db.close()
        return

    # 5 位示例作者
    authors = [
        Author(id="shakespeare", name="William Shakespeare", nationality="English",
               period="Elizabethan / Jacobean",
               bio="William Shakespeare (1564–1616) was an English playwright, poet, and actor, widely regarded as the greatest writer in the English language and the world's pre-eminent dramatist. His works include 39 plays, 154 sonnets, and several narrative poems.",
               wikipedia_url="https://en.wikipedia.org/wiki/William_Shakespeare"),
        Author(id="lu-xun", name="Lu Xun", name_native="鲁迅", nationality="Chinese",
               period="Modern Chinese (Early 20th Century)",
               bio="Lu Xun (1881–1936), born Zhou Shuren, was a leading figure of modern Chinese literature. Writing in both vernacular and classical Chinese, his short stories, essays, and translations exerted substantial influence on Chinese literature and popular culture after the May Fourth Movement.",
               wikipedia_url="https://en.wikipedia.org/wiki/Lu_Xun"),
        Author(id="tolstoy", name="Leo Tolstoy", name_native="Лев Николаевич Толстой", nationality="Russian",
               period="19th Century",
               bio="Count Lev Nikolayevich Tolstoy (1828–1910) was a Russian writer regarded as one of the greatest authors of all time. He received nominations for the Nobel Prize in Literature every year from 1902 to 1906.",
               wikipedia_url="https://en.wikipedia.org/wiki/Leo_Tolstoy"),
        Author(id="tagore", name="Rabindranath Tagore", name_native="রবীন্দ্রনাথ ঠাকুর", nationality="Indian",
               period="Late 19th / Early 20th Century",
               bio="Rabindranath Tagore (1861–1941) was a Bengali poet, writer, composer, philosopher, and painter. He reshaped Bengali literature and music, and was the first non-European to win the Nobel Prize in Literature in 1913.",
               wikipedia_url="https://en.wikipedia.org/wiki/Rabindranath_Tagore"),
        Author(id="dostoevsky", name="Fyodor Dostoevsky", name_native="Фёдор Михайлович Достоевский", nationality="Russian",
               period="19th Century",
               bio="Fyodor Mikhailovich Dostoevsky (1821–1881) was a Russian novelist, short story writer, essayist, and journalist. His literary works explore human psychology in the troubled political, social, and spiritual atmospheres of 19th-century Russia.",
               wikipedia_url="https://en.wikipedia.org/wiki/Fyodor_Dostoevsky"),
    ]
    db.add_all(authors)

    # 3 篇示例文章
    articles = [
        Article(
            slug="why-we-read-classics",
            title="Why We Still Read the Classics",
            excerpt="In an age of endless content, sitting down with a 150-year-old novel can feel almost subversive. But here is why it remains the most radical act you can perform.",
            content="## The Patience Problem\n\nIn an age of endless content, sitting down with a 150-year-old novel can feel almost subversive. Our feeds refresh every few seconds. Videos autoplay before we've decided whether to watch them. We scroll past a hundred headlines before breakfast.\n\nAnd yet — here is Tolstoy, demanding 1,200 pages of your attention. Here is George Eliot, spending an entire chapter describing a character's facial expression. The mismatch is almost comic.\n\nBut that mismatch is exactly the point.\n\n## What the Dead Can Teach Us\n\nTolstoy understood something about human nature that neuroscience is only now beginning to confirm: that our inner lives are not streams of dopamine hits. They are slow, contradictory, recursive. We love people we also resent. We hold beliefs we also doubt. We act against our own interests and then construct elaborate justifications for having done so.\n\nA tweet cannot capture this. A TikTok cannot capture this. Only the novel — with its unhurried accumulation of detail, its willingness to let characters be inconsistent, its refusal to reduce complexity to a takeaway — can.\n\nWhen Pierre Bezukhov wanders through Borodino, confused and terrified and strangely exhilarated, we are not being told what to think. We are being shown a human consciousness in motion. That is not content. That is wisdom.\n\n## The Antidote to Algorithmic Thinking\n\nHere is what concerns me: that we are losing the capacity for sustained attention not because our brains have changed, but because our environment has. We are not distracted; we are being distracted — by systems designed to capture and monetize every spare moment of cognitive capacity.\n\nReading a classic novel is, in this context, a radical act. You are not being optimized. You are not being monetized. Nobody is collecting data on which paragraphs you linger over. You are alone with another human consciousness — one that has been dead for a hundred years, perhaps — and you are thinking their thoughts after them.\n\nThere is no metric for this. There is no ROI. There is just the slow, stubborn work of becoming a person who can pay attention to something for longer than thirty seconds.",
            published_at=datetime(2026, 5, 20, 8, 0, 0),
            reading_time_minutes=6,
            tags=["reading", "literature", "culture"],
            featured=True,
        ),
        Article(
            slug="lu-xun-and-modern-china",
            title="Lu Xun and Modern China: A Century-Long Conversation",
            excerpt="A hundred years after Lu Xun wrote \"Save the children,\" re-reading \"A Madman's Diary\" reveals how the cannibalistic society he diagnosed still exists in new forms.",
            content="## Fear Under the Moonlight\n\n> Tonight the moon is very bright.\n>\n> I have not seen it for over thirty years; seeing it today, I felt extraordinarily refreshed. Only now did I realize that I had been living in a stupor for over thirty years. Still, I must be very careful. Why did the Zhao family's dog look at me twice?\n>\n> I have good reason to be afraid.\n\nThese are the opening lines of \"A Madman's Diary\" (狂人日记), published in 1918 — China's first modern short story. In just three paragraphs, Lu Xun establishes an atmosphere of paranoia and alienation that would define an entire generation of Chinese literature.\n\nWhat makes this opening so powerful is its indirection. The narrator does not tell us what he is afraid of. He tells us about the moonlight, about a dog's gaze, about a feeling of awakening from a thirty-year stupor. The terror is in the gaps between sentences.\n\n## From Cannibalism to Involution\n\nLu Xun's central metaphor — that Chinese feudal society was literally cannibalistic, consuming its own children — was shocking in 1918. It remains unsettling today.\n\nThe feudal rituals Lu Xun attacked have largely disappeared. Foot-binding, arranged marriages, the absolute authority of the patriarch — these are no longer the organizing principles of Chinese society. And yet, the deeper pattern Lu Xun identified — the way social systems can consume human beings while presenting their consumption as natural, even benevolent — has not gone away.\n\nToday we might call it \"involution\" (内卷) — the relentless competition that exhausts everyone while benefiting no one. We might call it the algorithm that optimizes your attention span into monetizable segments. We might call it the pressure to perform happiness on social media while feeling increasingly isolated.\n\nThe language has changed. The mechanism has not.\n\n## Why Lu Xun Still Matters\n\nLu Xun's greatest gift was his refusal to offer comfort. He did not write stories that made readers feel better about themselves or their society. He wrote stories that made it harder to look away.\n\nIn an era of algorithmic content optimization — where every piece of writing is A/B tested for engagement, where controversy is manufactured because it drives clicks, where the goal is always to give readers more of what they already want — Lu Xun's commitment to discomfort feels almost heroic.\n\nHe believed that literature should be a scalpel, not a bandage. A century later, we still need that scalpel.",
            published_at=datetime(2026, 5, 15, 8, 0, 0),
            reading_time_minutes=8,
            tags=["lu-xun", "chinese-literature", "society"],
            featured=True,
        ),
        Article(
            slug="solitude-in-literature",
            title="The Many Faces of Solitude in Literature",
            excerpt="From Hamlet's existential isolation to the Underground Man's spiteful withdrawal — a meditation on how great writers have portrayed what it means to be alone.",
            content="## The Solitary Self\n\nLiterature has always been obsessed with solitude — not just loneliness, but the deeper condition of being fundamentally separate from other human beings. Different eras and cultures have given this condition different names: alienation, existential dread, the dark night of the soul. But the experience itself seems universal.\n\n## Hamlet: The Birth of Interiority\n\nWhen Hamlet steps onto the stage and delivers \"To be, or not to be,\" he is not speaking to anyone. He is thinking, and we are eavesdropping. This was revolutionary.\n\nBefore Shakespeare, characters in drama declared their intentions. They spoke to be heard. Hamlet speaks to think, and in doing so, he invents a new kind of literary consciousness: the self that observes itself, that doubts its own motivations, that experiences itself as a problem to be solved.\n\nThe soliloquy is the first technology for representing human interiority. And its fundamental insight — that we are, in some essential way, alone with our own thoughts — has shaped literature ever since.\n\n## The Underground Man: Spite as Freedom\n\nDostoevsky's narrator in *Notes from Underground* takes solitude a step further. He is not just isolated; he is proud of it. His spitefulness, his refusal to consult a doctor, his deliberate embrace of irrationality — these are not symptoms of illness. They are assertions of freedom.\n\n\"I am a sick man... I am a spiteful man. I am an unattractive man.\"\n\nThe Underground Man refuses to be cured because being cured would mean being made predictable — and being predictable is, for him, the ultimate horror. Better to suffer freely than to be happy according to someone else's formula.\n\nThis is a distinctly modern kind of solitude: not the solitude of being alone, but the solitude of refusing to be understood.\n\n## Tagore: A Different Solitude\n\nAnd then there is Tagore, for whom solitude is not alienation but opportunity:\n\n> \"If you shed tears when you miss the sun, you also miss the stars.\"\n\nTagore's solitude is not the loneliness of the isolated self but the fruitful quiet in which wisdom grows. It is the solitude of the meditator, not the exile. It suggests that being alone with one's thoughts is not a curse but a gift — if we have the courage to sit still long enough to receive it.\n\n## The Thread\n\nWhat connects Hamlet, the Underground Man, and Tagore is this: each, in his own way, discovers that he is more than his social role. And the discovery is terrifying and liberating in equal measure.",
            published_at=datetime(2026, 4, 28, 8, 0, 0),
            reading_time_minutes=10,
            tags=["solitude", "psychology", "literary-analysis"],
            featured=False,
        ),
    ]
    db.add_all(articles)

    # 5 条示例摘录
    excerpts = [
        LiteraryExcerpt(
            slug="to-be-or-not-to-be",
            title="To Be, or Not to Be",
            content="To be, or not to be, that is the question:\nWhether 'tis nobler in the mind to suffer\nThe slings and arrows of outrageous fortune,\nOr to take arms against a sea of troubles\nAnd by opposing end them. To die—to sleep,\nNo more; and by a sleep to say we end\nThe heart-ache and the thousand natural shocks\nThat flesh is heir to: 'tis a consummation\nDevoutly to be wish'd. To die, to sleep;\nTo sleep, perchance to dream—ay, there's the rub:\nFor in that sleep of death what dreams may come,\nWhen we have shuffled off this mortal coil,\nMust give us pause. There's the respect\nThat makes calamity of so long life.",
            source="Hamlet, Act III, Scene I",
            source_year=1603,
            author_id="shakespeare",
            language="en",
            notes="Perhaps the most famous soliloquy in English literature. Every time I read it, I find a new layer of meaning in the tension between action and inaction, consciousness and oblivion. The phrase 'mortal coil' — suggesting both the turbulence of life and the body as something we might shuffle off like a garment — remains one of the most compressed metaphors in the language.",
            tags=["existentialism", "drama", "philosophy", "soliloquy"],
            featured=True,
        ),
        LiteraryExcerpt(
            slug="diary-of-a-madman-opening",
            title="狂人日记 — 开篇",
            content="今天晚上，很好的月光。\n\n我不见他，已是三十多年；今天见了，精神分外爽快。才知道以前的三十多年，全是发昏；然而须十分小心。不然，那赵家的狗，何以看我两眼呢？\n\n我怕得有理。",
            source="《狂人日记》(A Madman's Diary)",
            source_year=1918,
            author_id="lu-xun",
            language="zh",
            notes="The opening lines of China's first modern short story, published in 1918. In just a few sentences, Lu Xun establishes an atmosphere of paranoia and alienation. The moonlight motif and the questioning gaze of the dog are brilliantly unsettling. The final line — 我怕得有理 ('I have good reason to be afraid') — is one of the most chilling sentences in all of Chinese literature.",
            tags=["modern-chinese-literature", "social-criticism", "short-story"],
            featured=True,
        ),
        LiteraryExcerpt(
            slug="war-and-peace-opening",
            title="War and Peace — Opening Lines",
            content="\"Well, Prince, so Genoa and Lucca are now just family estates of the Buonapartes. But I warn you, if you don't tell me that this means war, if you still try to defend the infamies and horrors perpetrated by that Antichrist — I really believe he is Antichrist — I will have nothing more to do with you and you are no longer my friend, no longer my 'faithful slave,' as you call yourself! But how do you do? I see I have frightened you — sit down and tell me all the news.\"\n\nIt was in July, 1805, and the speaker was the well-known Anna Pavlovna Scherer, maid of honor and favorite of the Empress Marya Fedorovna.",
            source="War and Peace, Book One, Chapter 1",
            source_year=1869,
            author_id="tolstoy",
            language="en",
            translator="Louise and Aylmer Maude",
            notes="Tolstoy opens his epic by plunging us directly into a St. Petersburg soirée. The conversational opening in French-inflected salon speech immediately establishes the historical moment — Europe on the brink of Napoleonic war — and Anna Pavlovna's character in a single breathless paragraph. No prologue, no scene-setting, just the raw energy of human speech.",
            tags=["russian-literature", "historical-fiction", "epic", "opening-lines"],
            featured=True,
        ),
        LiteraryExcerpt(
            slug="tagore-stray-birds",
            title="Stray Birds — Selected Verses",
            content="If you shed tears when you miss the sun, you also miss the stars.\n\nDo not blame your food because you have no appetite.\n\nThe bird wishes it were a cloud.\nThe cloud wishes it were a bird.\n\nThe fish in the water is silent, the animal on the earth is noisy, the bird in the air is singing.\nBut Man has in him the silence of the sea, the noise of the earth and the music of the air.",
            source="Stray Birds (1916)",
            source_year=1916,
            author_id="tagore",
            language="en",
            notes="Tagore's aphoristic verses distill profound truths into single breaths. The observation about silence, noise, and music in human nature — that we contain the sea, the earth, and the sky within us — is one of the most beautiful characterizations of what it means to be human.",
            tags=["poetry", "aphorism", "bengali-literature", "wisdom"],
            featured=False,
        ),
        LiteraryExcerpt(
            slug="notes-from-underground-opening",
            title="Notes from Underground — Opening",
            content="I am a sick man... I am a spiteful man. I am an unattractive man. I believe my liver is diseased. However, I know nothing at all about my disease, and do not know for certain what ails me. I don't consult a doctor for it, and never have, though I have a respect for medicine and doctors. Besides, I am extremely superstitious, sufficiently so to respect medicine, anyway (I am well-educated enough not to be superstitious, but I am superstitious). No, I refuse to consult a doctor from spite. That you probably will not understand. Well, I understand it, though.",
            source="Notes from Underground, Part I, Chapter I",
            source_year=1864,
            author_id="dostoevsky",
            language="en",
            translator="Constance Garnett",
            notes="Dostoevsky's narrator introduces himself with a cascade of contradictions — sick but refusing treatment, educated but superstitious, spiteful yet self-aware. This opening revolutionized narrative voice in literature: the unreliable, hyper-self-conscious anti-hero who argues against his own best interests simply to assert his freedom.",
            tags=["russian-literature", "existentialism", "psychology", "first-person-narrative"],
            featured=False,
        ),
    ]
    db.add_all(excerpts)

    db.commit()
    print("Database seeded successfully!")
    print(f"  - {len(authors)} authors")
    print(f"  - {len(articles)} articles")
    print(f"  - {len(excerpts)} excerpts")
    db.close()


if __name__ == "__main__":
    seed()
