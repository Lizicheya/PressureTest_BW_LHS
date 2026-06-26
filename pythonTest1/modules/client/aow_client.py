#!/usr/bin/env python
# -*- coding: utf-8 -*-
'''
   Info:
       - File: PRJ_aow/aow_taskset.py
       - Author: Hong anHui
'''
from locust import User, task, between, TaskSet, events
from gevent.pool import Group
from gevent import Greenlet

class AowClient(User):
    def __init__(self, *args, **kwargs):
        super(AowClient, self).__init__(*args, **kwargs)
        # self._greenlet = Greenlet(self.run)
        # self._group = Group()

    def stop_user(self):
        # 停止当前用户的执行
        self.environment.runner.quit()


class LocustTaskSet(TaskSet):
    def handle_request(self, task_name, method):
        try:
            method()
        except Exception as e:
            self.client.LogDbg("Exception ******")
            self.report_failure(task_name, str(e))
        else:
            self.report_success(task_name)

    def report_failure(self, task_name, exception):
        events.request_failure.fire(
            request_type="gameSocket",
            name=task_name,
            response_time=int(self.client.handshakeTime * 1000),
            exception=exception,
            response_length=self.client.handshakeSize
        )

    def report_success(self, task_name):
        events.request_success.fire(
            request_type="gameSocket",
            name=task_name,
            response_time=int(self.client.handshakeTime * 1000),
            response_length=self.client.handshakeSize
        )

from .sprotoClient import Tcp
class UserClient:
    def __init__(self, user_index, environment):
        self.client = Tcp(environment)
        self.client.client_id = user_index
        self.client.LogDbg(f"Run in login for user {user_index}")
        self.logined_in = False

    def login(self, user_index):
        self.client.login.autoLogin(user_index)

    def handle_task(self, task_name, task_method):
        try:
            task_method()
        except Exception as e:
            self.client.LogDbg("Exception ******")
            self.report_failure(task_name, str(e))
        else:
            self.report_success(task_name)

    def report_failure(self, task_name, exception):
        events.request_failure.fire(
            request_type="gameSocket",
            name=task_name,
            response_time=int(self.client.handshakeTime * 1000),
            exception=exception,
            response_length=self.client.handshakeSize
        )

    def report_success(self, task_name):
        events.request_success.fire(
            request_type="gameSocket",
            name=task_name,
            response_time=int(self.client.handshakeTime * 1000),
            response_length=self.client.handshakeSize
        )