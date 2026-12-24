"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.ServiceChannelApi = void 0;
class ServiceChannelApi {
    constructor() {
        this.name = 'serviceChannelApi';
        this.displayName = 'ServiceChannel API';
        this.documentationUrl = 'https://developer.servicechannel.com/basics/general/authentication/';
        this.properties = [
            {
                displayName: 'Environment',
                name: 'environment',
                type: 'options',
                default: 'production',
                options: [
                    { name: 'Production', value: 'production' },
                    { name: 'Sandbox2', value: 'sandbox' },
                ],
                description: 'Production hits login/api.servicechannel.com. Sandbox2 hits sb2login/sb2api.servicechannel.com.',
            },
            {
                displayName: 'Client ID',
                name: 'clientId',
                type: 'string',
                default: '',
                required: true,
            },
            {
                displayName: 'Client Secret',
                name: 'clientSecret',
                type: 'string',
                typeOptions: { password: true },
                default: '',
                required: true,
            },
            {
                displayName: 'Username',
                name: 'username',
                type: 'string',
                default: '',
                required: true,
            },
            {
                displayName: 'Password',
                name: 'password',
                type: 'string',
                typeOptions: { password: true },
                default: '',
                required: true,
            },
        ];
        this.test = {
            request: {
                baseURL: '={{$credentials.environment === "sandbox" ? "https://sb2api.servicechannel.com" : "https://api.servicechannel.com"}}',
                url: '/v3/workorders',
                method: 'GET',
                qs: { $top: 1 },
            },
        };
    }
    async authenticate(credentials, requestOptions) {
        var _a;
        const env = credentials.environment;
        const tokenUrl = env === 'sandbox'
            ? 'https://sb2login.servicechannel.com/oauth/token'
            : 'https://login.servicechannel.com/oauth/token';
        const basic = Buffer.from(`${credentials.clientId}:${credentials.clientSecret}`).toString('base64');
        const body = new URLSearchParams({
            grant_type: 'password',
            username: credentials.username,
            password: credentials.password,
        }).toString();
        const tokenRes = await fetch(tokenUrl, {
            method: 'POST',
            headers: {
                Authorization: `Basic ${basic}`,
                'Content-Type': 'application/x-www-form-urlencoded',
                Accept: 'application/json',
            },
            body,
        });
        if (!tokenRes.ok) {
            const errText = await tokenRes.text();
            throw new Error(`ServiceChannel token endpoint returned ${tokenRes.status}: ${errText}`);
        }
        const parsed = (await tokenRes.json());
        if (!(parsed === null || parsed === void 0 ? void 0 : parsed.access_token)) {
            throw new Error('ServiceChannel token endpoint returned no access_token');
        }
        requestOptions.headers = {
            ...((_a = requestOptions.headers) !== null && _a !== void 0 ? _a : {}),
            Authorization: `Bearer ${parsed.access_token}`,
        };
        return requestOptions;
    }
}
exports.ServiceChannelApi = ServiceChannelApi;
//# sourceMappingURL=ServiceChannelApi.credentials.js.map