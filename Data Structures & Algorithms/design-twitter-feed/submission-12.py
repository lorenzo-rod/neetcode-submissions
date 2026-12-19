from collections import defaultdict, deque
import heapq
class Twitter:

    def __init__(self):
        self.followees = defaultdict(set)
        self.tweets = defaultdict(deque)
        self.timestamp = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.timestamp, tweetId))
        self.timestamp += 1
        if len(self.tweets[userId]) > 10:
            self.tweets[userId].popleft()

    def getNewsFeed(self, userId: int) -> List[int]:
        self.followees[userId].add(userId)
        data = []
        for followeeId in self.followees[userId]:
            idx = len(self.tweets[followeeId]) - 1
            if idx > -1:
                time, tweetId = self.tweets[followeeId][idx]
                data.append((time, tweetId, idx, followeeId))
        heapq.heapify_max(data)
        
        res = []

        while data and len(res) < 10:
            _, tweetId, idx, followeeId = heapq.heappop_max(data)
            res.append(tweetId)
            if idx > 0:
                time, tweetId = self.tweets[followeeId][idx-1]
                heapq.heappush_max(data, (time, tweetId, idx - 1, followeeId))
        
        return res
        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followees[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followees[followerId].discard(followeeId)
        
