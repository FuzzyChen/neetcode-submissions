class Twitter:

    def __init__(self):
        self.time = 0
        self.tweetMap = defaultdict(list) # userid:[t1,t2]
        self.followMap = defaultdict(set) # userid:[u1,u2]

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweetMap[userId].append([self.time,tweetId])

    def getNewsFeed(self, userId: int) -> List[int]:
        followList = self.followMap[userId] 
        allT = self.tweetMap[userId].copy()
        for followee in followList:
            allT += self.tweetMap[followee]
        allT.sort(key = lambda x: -x[0])
        return [t[1] for t in allT[:10] ]

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].discard(followeeId)
