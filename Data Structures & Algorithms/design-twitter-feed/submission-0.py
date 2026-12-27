class Twitter:

    def __init__(self):
        self.count = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)


    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.count, tweetId))
        self.count += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        for user in list(self.following[userId]) + [userId]:
            for time, tweet in self.tweets[user]:
                heapq.heappush(heap, (time, tweet))
                if len(heap) > 10:
                    heapq.heappop(heap)
        return [tweetId for time, tweetId in sorted(heap, reverse=True)]
        

        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
